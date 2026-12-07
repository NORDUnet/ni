# -*- coding: utf-8 -*-

"""
API resources for scan feature

@author: markus
"""
from tastypie.resources import Resource, ModelResource
from tastypie.authentication import ApiKeyAuthentication
from tastypie.authorization import Authorization
from tastypie.exceptions import BadRequest

from ..nerds import NmapConsumer, JuniperConsumer


class NerdsResource(Resource):
    class Meta:
        authentication = ApiKeyAuthentication()
        authorization = Authorization()
        list_allowed_methods=['post']
        detail_allowed_methods=None


    def obj_create(self, bundle, **kwargs):
        consumer = self.get_consumer(bundle.data)
        if consumer:
            consumer.process()
        else:
            raise BadRequest('Could not find a nerds consumer that matches supplied data')
        return bundle

    def get_resource_uri(self, bundle_or_obj=None, url_name='api_dispatch_list'):
        # NERDS data has no detail resource (bundle.obj is None), so always point at the list URI.
        # Otherwise tastypie's post_list fails building a detail URI and returns 500 after processing.
        return super().get_resource_uri(None, url_name='api_dispatch_list')

    def get_consumer(self, data):
        host = data['host']
        if 'nmap_services_py' in host:
            return NmapConsumer(data)
        if 'juniper_conf' in host:
            return JuniperConsumer(data)
        return None


