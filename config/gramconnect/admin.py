from django.contrib import admin

from .models import State,District, Block, GramPanchayat, Village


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