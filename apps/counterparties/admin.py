from django.contrib import admin

from .models import Contact, Counterparty


class ContactInline(admin.TabularInline):
    model = Contact
    extra = 0


@admin.register(Counterparty)
class CounterpartyAdmin(admin.ModelAdmin):
    list_display = ("name", "kind", "inn", "created_at")
    list_filter = ("kind",)
    search_fields = ("name", "inn")
    inlines = [ContactInline]


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("full_name", "counterparty", "position", "email", "is_primary")
    list_filter = ("is_primary",)
    search_fields = ("full_name", "email", "phone")
