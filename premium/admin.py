

from django.contrib import admin
from .models import Consultation, PremiumVideo, PremiumProfile


admin.site.register(PremiumVideo)

@admin.register(PremiumProfile)
class PremiumProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'is_premium', 'paid_on', 'phone')
    list_filter = ('is_premium',)
    search_fields = ('user__username', 'phone')


@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ('user', 'status', 'created_at')
    list_filter = ('status',)
    fields = ('user', 'message', 'status', 'admin_reply')