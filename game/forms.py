from django import forms
from .models import GameSettings, Team


class GameSettingsForm(forms.ModelForm):
    class Meta:
        model = GameSettings
        fields = [
            "current_turn",
            "total_turns",
            "background_photo",
        ]


class TeamForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = [
            "name",
            "current_coins",
            "total_coins",
            "current_stars",
            "items_used",
            "spaces_traveled",
            "good_spaces",
            "bad_spaces",
            "event_spaces",
            "minigame_coins",
            "toll_coins",
            "team_color",
            "photo",
            "display_order",
        ]

        widgets = {
            "team_color": forms.TextInput(attrs={
                "placeholder": "#3b82f6",
            }),
        }
