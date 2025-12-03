from extras.plugins import PluginTemplateExtension
from django.conf import settings

class SiteMapExtension(PluginTemplateExtension):
    model = 'dcim.site'

    def right_page(self):
        obj = self.context['object']
        if obj.latitude and obj.longitude:
            return self.render('netbox_map/inc/map_panel.html', extra_context={
                'stadia_api_key': settings.PLUGINS_CONFIG['netbox_map']['stadia_api_key'],
                'map_id': 'map_right',
                'height': '400px',
                'zoom': 13
            })
        return ''

    def full_width_page(self):
        obj = self.context['object']
        if obj.latitude and obj.longitude:
            return self.render('netbox_map/inc/map_panel.html', extra_context={
                'stadia_api_key': settings.PLUGINS_CONFIG['netbox_map']['stadia_api_key'],
                'map_id': 'map_full',
                'height': '600px',
                'zoom': 15
            })
        return ''

    def buttons(self):
        obj = self.context['object']
        if obj.latitude and obj.longitude:
            return [
                {
                    'label': 'Map',
                    'icon': 'mdi mdi-map',
                    'color': 'info',
                    'group': 'Views',
                    'url': f"/plugins/map/sites/{obj.pk}/map/"
                }
            ]
        return []

template_extensions = [SiteMapExtension]
