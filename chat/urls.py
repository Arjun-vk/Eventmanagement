from django.contrib import admin
from django.urls import path
from . import views

app_name='chat'


urlpatterns = [
   path('vendor_inbox',views.vendor_inbox,name='vendor_inbox'),
   path('user_inbox',views.user_inbox,name='user_inbox'),
   path("start-chat/<int:id>/", views.start_chat, name="start_chat"),
   path('chat_room/<int:id>',views.chat_room,name='chat_room'),

]