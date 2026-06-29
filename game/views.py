from django.contrib.admin.views.decorators import staff_member_required
from django.forms import modelformset_factory
from django.shortcuts import redirect, render

from .forms import GameSettingsForm, TeamForm
from .models import GameSettings, Team


DEFAULT_TEAMS = [
    ("Team 1", "#ef4444"),
    ("Team 2", "#3b82f6"),
    ("Team 3", "#22c55e"),
    ("Team 4", "#a855f7"),
]


def ensure_four_teams_exist():
    existing_count = Team.objects.count()

    for index in range(existing_count, 4):
        name, color = DEFAULT_TEAMS[index]
        Team.objects.create(
            name=name,
            team_color=color,
            display_order=index,
        )


def get_ranked_teams():
    teams = list(Team.objects.all())

    teams.sort(
        key=lambda team: (
            -team.current_stars,
            -team.current_coins,
            team.display_order,
            team.id,
        )
    )

    ranked = []
    previous_key = None
    previous_place = 0

    for index, team in enumerate(teams, start=1):
        ranking_key = (team.current_stars, team.current_coins)

        if ranking_key == previous_key:
            place = previous_place
        else:
            place = index

        ranked.append({
            "team": team,
            "place": place,
        })

        previous_key = ranking_key
        previous_place = place

    return ranked


def scoreboard(request):
    ensure_four_teams_exist()

    settings = GameSettings.load()
    ranked_teams = get_ranked_teams()

    return render(request, "game/scoreboard.html", {
        "settings": settings,
        "ranked_teams": ranked_teams,
    })


@staff_member_required
def control_panel(request):
    ensure_four_teams_exist()

    settings = GameSettings.load()

    TeamFormSet = modelformset_factory(
        Team,
        form=TeamForm,
        extra=0,
        max_num=4,
    )

    queryset = Team.objects.all().order_by("display_order", "id")

    if request.method == "POST":
        settings_form = GameSettingsForm(
            request.POST,
            request.FILES,
            instance=settings,
        )
        team_formset = TeamFormSet(
            request.POST,
            request.FILES,
            queryset=queryset,
        )

        if settings_form.is_valid() and team_formset.is_valid():
            settings_form.save()
            team_formset.save()
            return redirect("control_panel")

    else:
        settings_form = GameSettingsForm(instance=settings)
        team_formset = TeamFormSet(queryset=queryset)

    return render(request, "game/control_panel.html", {
        "settings_form": settings_form,
        "team_formset": team_formset,
    })
