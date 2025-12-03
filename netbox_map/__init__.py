from extras.plugins import PluginConfig

class NetBoxMapConfig(PluginConfig):
    name = 'netbox_map'
    verbose_name = 'NetBox Map'
    description = 'Display models on a map using MapLibre GL JS'
    version = '0.1'
    author = 'User'
    author_email = 'user@example.com'
    base_url = 'map'
    required_settings = []
    default_settings = {
        'stadia_api_key': 'e0109253-b502-41de-9dd2-8a80bb3b1a09',
    }

config = NetBoxMapConfig
