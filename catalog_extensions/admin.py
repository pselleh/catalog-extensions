from django.contrib import admin

from catalog_extensions.models.category import CatalogCategory
from catalog_extensions.models.course import (
    CourseRunFacultyAssignment,
    MicrocourseCatalogMetadata,
)
from catalog_extensions.models.program import (
    CertificateProgramCatalogMetadata,
    ProgramCourseRequirement,
    ProgramFacultyAssignment,
)


@admin.register(CatalogCategory)
class CatalogCategoryAdmin(admin.ModelAdmin):
    list_display = (
        "key",
        "name",
        "parent",
        "display_order",
        "is_active",
        "modified",
    )
    list_filter = ("is_active", "parent")
    search_fields = (
        "key",
        "name",
        "description",
        "parent__name",
    )
    ordering = (
        "display_order",
        "name",
    )


@admin.register(MicrocourseCatalogMetadata)
class MicrocourseCatalogMetadataAdmin(admin.ModelAdmin):
    list_display = (
        "course_run",
        "primary_catalog_category",
        "duration_minutes",
        "catalog_status",
        "catalog_visibility",
        "access_scope",
        "standalone_enrollment_allowed",
        "modified",
    )
    list_filter = (
        "catalog_status",
        "catalog_visibility",
        "access_scope",
        "primary_catalog_category",
        "catalog_categories",
    )
    search_fields = (
        "course_run__key",
        "course_run__course__title",
        "primary_catalog_category__key",
        "catalog_categories__key",
    )
    filter_horizontal = ("catalog_categories",)


@admin.register(CertificateProgramCatalogMetadata)
class CertificateProgramCatalogMetadataAdmin(admin.ModelAdmin):
    list_display = (
        "program_code",
        "program",
        "primary_catalog_category",
        "catalog_status",
        "catalog_visibility",
        "access_scope",
        "pacing",
        "price",
        "currency",
        "modified",
    )
    list_filter = (
        "catalog_status",
        "catalog_visibility",
        "access_scope",
        "currency",
        "primary_catalog_category",
        "catalog_categories",
    )
    search_fields = (
        "program_code",
        "program__title",
        "primary_catalog_category__key",
        "catalog_categories__key",
    )
    filter_horizontal = ("catalog_categories",)


@admin.register(ProgramCourseRequirement)
class ProgramCourseRequirementAdmin(admin.ModelAdmin):
    list_display = (
        "program",
        "sequence",
        "course_run",
        "required",
    )
    list_filter = ("required",)
    search_fields = (
        "program__title",
        "course_run__key",
    )


@admin.register(ProgramFacultyAssignment)
class ProgramFacultyAssignmentAdmin(admin.ModelAdmin):
    list_display = (
        "program",
        "display_order",
        "person",
        "role",
        "is_primary",
    )
    list_filter = (
        "role",
        "is_primary",
    )
    search_fields = (
        "program__title",
        "person__given_name",
        "person__family_name",
    )


@admin.register(CourseRunFacultyAssignment)
class CourseRunFacultyAssignmentAdmin(admin.ModelAdmin):
    list_display = (
        "course_run",
        "display_order",
        "person",
        "role",
    )
    list_filter = ("role",)
    search_fields = (
        "course_run__key",
        "person__given_name",
        "person__family_name",
    )
