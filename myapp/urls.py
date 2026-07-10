from django.urls import path
from . import views

urlpatterns = [
    path("", views.book_list, name="book_list"),
    path("add-book/", views.add_book, name="add_book"),
    path("edit-book/<int:id>/", views.Edit_book, name="edit_book"),

    path("issue/<int:id>/", views.issue_book, name='issue_book'),
    path("return/<int:id>/", views.return_book, name='return_book'),


]