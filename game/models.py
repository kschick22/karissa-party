from django.core.validators import MinValueValidator
from django.db import models


class GameSettings(models.Model):
    current_turn = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    total_turns = models.PositiveIntegerField(default=10, validators=[MinValueValidator(1)])
    background_photo = models.ImageField(
        upload_to="backgrounds/",
        blank=True,
        null=True,
    )

    def save(self, *args, **kwargs):
        # Singleton-style settings row.
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return f"Turn {self.current_turn} / {self.total_turns}"


class Team(models.Model):
    name = models.CharField(max_length=100)

    current_coins = models.IntegerField(default=0)
    total_coins = models.IntegerField(default=0)
    current_stars = models.IntegerField(default=0)

    items_used = models.IntegerField(default=0)
    spaces_traveled = models.IntegerField(default=0)
    good_spaces = models.IntegerField(default=0)
    bad_spaces = models.IntegerField(default=0)
    event_spaces = models.IntegerField(default=0)
    minigame_coins = models.IntegerField(default=0)
    toll_coins = models.IntegerField(default=0)

    # Use a CSS color value, preferably hex: "#7c3aed", "#dc2626", etc.
    team_color = models.CharField(max_length=32, default="#3b82f6")

    photo = models.ImageField(
        upload_to="team_photos/",
        blank=True,
        null=True,
    )

    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.name
