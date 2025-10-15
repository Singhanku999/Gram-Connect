from django.db import models
from django.contrib.auth.models import User

# --- Administrative Hierarchy Models ---

class State(models.Model):
    state_name = models.CharField(max_length=100, unique=True)
    status = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="state_created")
    created_on = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="state_updated")
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.state_name

class District(models.Model):
    state = models.ForeignKey(State, on_delete=models.CASCADE, null=True, blank=True, related_name="districts")
    district_name = models.CharField(max_length=100, unique=True)
    status = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="district_created")
    created_on = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="district_updated")
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        # Added check for self.state in case the FK is null
        state_name = self.state.state_name if self.state else "N/A"
        return f"{self.district_name} ({state_name})"

class Block(models.Model):
    district = models.ForeignKey(District, on_delete=models.CASCADE, null=True, blank=True, related_name="blocks")
    block_name = models.CharField(max_length=100)
    status = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="block_created")
    created_on = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="block_updated")
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        district_name = self.district.district_name if self.district else "N/A"
        return f"{self.block_name} ({district_name})"

class GramPanchayat(models.Model):
    block = models.ForeignKey(Block, on_delete=models.CASCADE, related_name="panchayats")
    panchayat_name = models.CharField(max_length=100)
    status = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="panchayat_created")
    created_on = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="panchayat_updated")
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.panchayat_name} ({self.block.block_name})"

class Village(models.Model):
    panchayat = models.ForeignKey(GramPanchayat, on_delete=models.CASCADE, related_name="villages")
    village_name = models.CharField(max_length=100)
    status = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="village_created")
    created_on = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="village_updated")
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.village_name} ({self.panchayat.panchayat_name})"

# --- New Models with Correct Indentation ---

# 1. Role Master (Role Master)
class Role(models.Model):
    name = models.CharField(
        max_length=50,
        unique=True,
        choices=[
            ('admin', 'Admin'),
            ('spoc', 'Single Point of Contact'),
            ('stakeholder', 'Stakeholder'),
            ('villager', 'Villager') # Added a role for general users
        ]
    )
    description = models.TextField(blank=True, null=True)
    status = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="role_created")
    created_on = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="role_updated")
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

# 2. User Master (Profile/User Extension)
# This links Django's built-in User to the custom Role
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.ForeignKey(Role, on_delete=models.PROTECT, related_name='users', null=True, blank=True)
    phone_number = models.CharField(max_length=15, unique=True, null=True, blank=True)
    # Add any other core user-related fields here if needed
    status = models.BooleanField(default=True)
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.role.name if self.role else 'No Role'}"

# 3. Villagers Registration (Villager/Citizen Data)
# This captures details for users registering as villagers, separate from general system users.
class Villager(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='villager_info', null=True, blank=True)
    name = models.CharField(max_length=200)
    father_name = models.CharField(max_length=200, blank=True, null=True)
    date_of_birth = models.DateField(null=True, blank=True)
    contact_number = models.CharField(max_length=15, unique=True)
    # Changed to unique=False to avoid conflicts if Villagers register without an Aadhaar
    aadhaar_number = models.CharField(max_length=12, unique=True, null=True, blank=True) 
    
    # Location mapping - links the villager to the lowest administrative unit
    village = models.ForeignKey(Village, on_delete=models.SET_NULL, null=True, related_name="villagers")
    
    status = models.BooleanField(default=True)
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


# 4. User Mapping (Area of Responsibility for Admins/SPOCs)
class UserAreaMapping(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="area_mappings")
    
    # Use generic foreign key or multiple optional FKs to handle mapping to State, District, Block, or GramPanchayat
    # For simplicity, we'll use optional foreign keys here.
    state = models.ForeignKey(State, on_delete=models.CASCADE, null=True, blank=True)
    district = models.ForeignKey(District, on_delete=models.CASCADE, null=True, blank=True)
    block = models.ForeignKey(Block, on_delete=models.CASCADE, null=True, blank=True)
    panchayat = models.ForeignKey(GramPanchayat, on_delete=models.CASCADE, null=True, blank=True)
    
    is_primary_area = models.BooleanField(default=False) # If a user has multiple responsibilities
    
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="mapping_created")
    created_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # Dynamically determine the mapped area for better readability
        area = self.panchayat or self.block or self.district or self.state
        area_name = str(area) if area else "No Specific Area"
        return f"{self.user.username} mapped to {area_name}"

# 5. Document Master (types of document)
class DocumentType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    status = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="doctype_created")
    created_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

# 6. User Document (user wise upload document with verify option)
class UserDocument(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="documents")
    document_type = models.ForeignKey(DocumentType, on_delete=models.PROTECT) # Protects deletion of document types
    file = models.FileField(upload_to='user_documents/')
    upload_date = models.DateTimeField(auto_now_add=True)
    
    is_verified = models.BooleanField(default=False)
    verified_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="verified_documents")
    verification_date = models.DateTimeField(null=True, blank=True)
    
    status = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.username}'s {self.document_type.name}"

# 7. Complaint Type (types of complaint)
class ComplaintType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    
    status = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="complainttype_created")
    created_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

# 8. Complaint Registration (complain registration)
class Complaint(models.Model):
    STATUS_CHOICES = [
        ('NEW', 'New'),
        ('IP', 'In Progress'),
        ('RES', 'Resolved'),
        ('REJ', 'Rejected'),
        ('CLO', 'Closed')
    ]
    
    # Link to the Villager who raised the complaint
    villager = models.ForeignKey(Villager, on_delete=models.PROTECT, related_name="complaints_raised")
    complaint_type = models.ForeignKey(ComplaintType, on_delete=models.PROTECT, related_name="complaints")
    
    title = models.CharField(max_length=255)
    description = models.TextField()
    submission_date = models.DateTimeField(auto_now_add=True)
    
    # Location of the complaint (can be the villager's location or specific location)
    location_details = models.CharField(max_length=255, blank=True, null=True)
    
    current_status = models.CharField(max_length=3, choices=STATUS_CHOICES, default='NEW')
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="complaints_assigned")
    
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="complaint_updated")
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Complaint #{self.id}: {self.title}"

# --- Recommended Additional Model: Complaint History ---

class ComplaintHistory(models.Model):
    complaint = models.ForeignKey(Complaint, on_delete=models.CASCADE, related_name='history')
    timestamp = models.DateTimeField(auto_now_add=True)
    # Logs the status change (e.g., 'NEW' -> 'IP') or a comment
    status_change = models.CharField(max_length=3, choices=Complaint.STATUS_CHOICES, blank=True, null=True)
    comment = models.TextField(blank=True, null=True)
    # The user who performed the action (e.g., SPOC who updated the status)
    changed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='complaint_actions')

    def __str__(self):
        action = f"Status changed to {self.status_change}" if self.status_change else "Comment Added"
        return f"{self.complaint.id} - {action} by {self.changed_by.username if self.changed_by else 'System'}"