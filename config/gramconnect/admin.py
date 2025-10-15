# gramconnect/admin.py (Ensure this is in your application's admin.py file)

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import (
    State, District, Block, GramPanchayat, Village,
    Role, Profile, Villager, UserAreaMapping,
    DocumentType, UserDocument,
    ComplaintType, Complaint, ComplaintHistory
)

# --- USER MANAGEMENT ADMINS ---

# Inline Profile model with User Admin
class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    verbose_name_plural = 'Profile'
    # Exclude created_on and updated_on if you don't want them editable
    # fields = ('role', 'phone_number', 'status',) 

# Custom User Admin to include the Profile inline
class CustomUserAdmin(BaseUserAdmin):
    inlines = (ProfileInline,)
    # Optionally add role to the list display if you want:
    # list_display = BaseUserAdmin.list_display + ('get_role',)
    
    # def get_role(self, obj):
    #     return obj.profile.role.name if hasattr(obj, 'profile') and obj.profile.role else 'N/A'
    # get_role.short_description = 'Role'

# Re-register UserAdmin
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

# Role Admin
@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ("name", "description", "status")
    list_filter = ("status",)
    search_fields = ("name",)

# Villager Admin
@admin.register(Villager)
class VillagerAdmin(admin.ModelAdmin):
    list_display = ("name", "contact_number", "aadhaar_number", "village", "status")
    search_fields = ("name", "contact_number", "aadhaar_number")
    list_filter = ("status", "village__panchayat__block__district__state") # Filter by state/location

# User Area Mapping Admin
@admin.register(UserAreaMapping)
class UserAreaMappingAdmin(admin.ModelAdmin):
    list_display = ("user", "state", "district", "block", "panchayat", "is_primary_area")
    list_filter = ("is_primary_area", "state", "district", "block", "panchayat")
    search_fields = ("user__username", "user__email")


# --- DOCUMENT MANAGEMENT ADMINS ---

@admin.register(DocumentType)
class DocumentTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "status", "created_on")

@admin.register(UserDocument)
class UserDocumentAdmin(admin.ModelAdmin):
    list_display = ("user", "document_type", "upload_date", "is_verified", "verified_by", "verification_date")
    list_filter = ("is_verified", "document_type")
    search_fields = ("user__username", "document_type__name")


# --- COMPLAINT MANAGEMENT ADMINS ---

@admin.register(ComplaintType)
class ComplaintTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "status", "created_on")
    search_fields = ("name",)

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "villager", "complaint_type", "submission_date", "current_status", "assigned_to")
    list_filter = ("current_status", "complaint_type", "assigned_to")
    search_fields = ("title", "description", "villager__name")
    readonly_fields = ("submission_date",)

@admin.register(ComplaintHistory)
class ComplaintHistoryAdmin(admin.ModelAdmin):
    list_display = ("complaint", "timestamp", "status_change", "changed_by")
    list_filter = ("status_change", "changed_by")
    search_fields = ("complaint__title", "comment")


# --- ADMINISTRATIVE HIERARCHY ADMINS (Your Original Code) ---

# State Admin
@admin.register(State)
class StateAdmin(admin.ModelAdmin):
    list_display = ("id", "state_name", "status", "created_by", "created_on", "updated_by", "updated_on")
    search_fields = ("state_name",)
    list_filter = ("status", "created_on")


# District Admin
@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ("id", "district_name", "get_state", "status", "created_by", "created_on", "updated_by", "updated_on")
    search_fields = ("district_name", "state__state_name")
    list_filter = ("status", "state")

    def get_state(self, obj):
        return obj.state
    get_state.short_description = "State"


# Block Admin
@admin.register(Block)
class BlockAdmin(admin.ModelAdmin):
    list_display = ("id", "block_name", "get_state", "district", "status", "created_by", "created_on", "updated_by", "updated_on")
    search_fields = ("block_name", "district__district_name", "district__state__state_name")
    list_filter = ("status", "district")

    def get_state(self, obj):
        return obj.district.state
    get_state.short_description = "State"


# Gram Panchayat Admin
@admin.register(GramPanchayat)
class GramPanchayatAdmin(admin.ModelAdmin):
    list_display = ("id", "panchayat_name", "get_state", "get_district", "block", "status", "created_by", "created_on", "updated_by", "updated_on")
    search_fields = ("panchayat_name", "block__block_name", "block__district__district_name", "block__district__state__state_name")
    list_filter = ("status", "block")

    def get_state(self, obj):
        return obj.block.district.state
    get_state.short_description = "State"

    def get_district(self, obj):
        return obj.block.district
    get_district.short_description = "District"


# Village Admin
@admin.register(Village)
class VillageAdmin(admin.ModelAdmin):
    list_display = ("id", "village_name", "get_state", "get_district", "get_block", "panchayat", "status", "created_by", "created_on", "updated_by", "updated_on")
    search_fields = ("village_name", "panchayat__panchayat_name", "panchayat__block__block_name", "panchayat__block__district__district_name", "panchayat__block__district__state__state_name")
    list_filter = ("status", "panchayat")

    def get_state(self, obj):
        return obj.panchayat.block.district.state
    get_state.short_description = "State"

    def get_district(self, obj):
        return obj.panchayat.block.district
    get_district.short_description = "District"

    def get_block(self, obj):
        return obj.panchayat.block
    get_block.short_description = "Block"