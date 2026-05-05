from django.shortcuts import render
from django.views.generic import ListView, DetailView
from album.models import Team, Player

class TeamListView(ListView):
    model = Team

class TeamDetailView(DetailView):
    model = Team
    template_name = "album/team_detail.html"
    context_object_name = "team"

class PlayerListView(ListView):
    model = Player

class PlayerDetailView(DetailView):
    model = Player
    template_name = "album/player_detail.html"
    context_object_name = "Player"
