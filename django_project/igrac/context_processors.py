from django.conf import settings

from igrac.models.projection_default import DatasetDefaultProjection, MapDefaultProjection
from igrac.models.site_preference import SitePreference

from .utilities import get_default_filter_by_group


def extra_context(request):
    """Global values to pass to templates"""
    banner_url = None
    pref = SitePreference.objects.first()
    if pref and pref.banner:
        banner_url = pref.banner.url

    defaults = dict(
        DEFAULT_GROUP_FILTER=get_default_filter_by_group(request.user),
        GOOGLE_ANALYTIC_KEY=settings.GOOGLE_ANALYTIC_KEY,
        BANNER_URL=banner_url,
        HELP_PAGE_URL=pref.help_page_url if pref else None,
    )

    return defaults


def default_projection(request):
    """Default projection per resource, grouped by CRS."""
    projections = {}

    def _group(crs):
        return projections.setdefault(crs, {"Maps": [], "Datasets": []})

    for map_id, crs in MapDefaultProjection.objects.values_list("map_id", "projection"):
        _group(crs)["Maps"].append(map_id)

    for dataset_id, crs in DatasetDefaultProjection.objects.values_list("dataset_id", "projection"):
        _group(crs)["Datasets"].append(dataset_id)

    return dict(DEFAULT_PROJECTION=projections)
