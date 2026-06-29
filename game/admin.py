from django.contrib import admin
from .models import GameSettings, Team


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "current_stars",
        "current_coins",
        "total_coins",
        "team_color",
        "display_order",
    )


@admin.register(GameSettings)
class GameSettingsAdmin(admin.ModelAdmin):
    list_display = (
        "current_turn",
        "total_turns",
    )
