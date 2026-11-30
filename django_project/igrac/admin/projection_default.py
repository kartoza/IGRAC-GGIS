from django.contrib import admin

from igrac.models.projection_default import DatasetDefaultProjection, MapDefaultProjection


@admin.register(DatasetDefaultProjection)
class DatasetDefaultProjectionAdmin(admin.ModelAdmin):
    list_display = ("dataset", "projection")
    raw_id_fields = ("dataset",)


@admin.register(MapDefaultProjection)
class MapDefaultProjectionAdmin(admin.ModelAdmin):
    list_display = ("map", "projection")
    raw_id_fields = ("map",)
