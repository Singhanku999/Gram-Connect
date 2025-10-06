from django.db import models
from django.contrib.auth.models import User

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
    state = models.ForeignKey(State, on_delete=models.CASCADE,null=True,blank=True, related_name="districts")
    district_name = models.CharField(max_length=100, unique=True)
    status = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="district_created")
    created_on = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="district_updated")
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.district_name} ({self.state.state_name})"

class Block(models.Model):
    district = models.ForeignKey(District, on_delete=models.CASCADE, null=True, blank=True, related_name="blocks")
    block_name = models.CharField(max_length=100)
    status = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="block_created")
    created_on = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="block_updated")
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.block_name} ({self.district.district_name})"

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
