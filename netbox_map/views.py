from django.views.generic import View
from django.shortcuts import get_object_or_404, render
from dcim.models import Site
from django.conf import settings
from django.contrib.auth.mixins import PermissionRequiredMixin

class SiteMapView(PermissionRequiredMixin, View):
    permission_required = 'dcim.view_site'

    def get(self, request, pk):
        site = get_object_or_404(Site, pk=pk)
        return render(request, 'netbox_map/full_map_page.html', {
            'object': site,
            'stadia_api_key': settings.PLUGINS_CONFIG['netbox_map']['stadia_api_key'],
            'map_id': 'map_standalone',
            'height': 'calc(100vh - 200px)', # Adjust for header/footer
            'zoom': 15
        })
