
import flet as ft
import json
import os

DATA_FILE = "notes.json"


def load_notes():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_notes(notes):
    with open(DATA_FILE, "w") as f:
        json.dump(notes, f, indent=4)


def main(page: ft.Page):
    page.title = "Proxlight Notes App"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO

    notes = load_notes()

    note_input = ft.TextField(
        hint_text="Write your note here...",
        multiline=True,
        expand=True,
        min_lines=3,
    )

    notes_column = ft.Column(spacing=10)

    def refresh_notes():
        notes_column.controls.clear()
        for index, note in enumerate(notes):
            notes_column.controls.append(
                ft.Card(
                    content=ft.Container(
                        padding=15,
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Text(note, expand=True),
                                ft.IconButton(
                                    icon=ft.icons.DELETE,
                                    icon_color="red",
                                    on_click=lambda e, i=index: delete_note(i),
                                ),
                            ],
                        ),
                    )
                )
            )
        page.update()

    def add_note(e):
        text = note_input.value.strip()
        if text == "":
            return
        notes.append(text)
        save_notes(notes)
        note_input.value = ""
        refresh_notes()

    def delete_note(index):
        notes.pop(index)
        save_notes(notes)
        refresh_notes()

    add_button = ft.ElevatedButton(
        text="Add Note",
        icon=ft.icons.ADD,
        on_click=add_note,
    )

    page.add(
        ft.Text("📝 Proxlight Note-Taking App", size=24, weight=ft.FontWeight.BOLD),
        note_input,
        add_button,
        ft.Divider(),
        ft.Text("Your Notes", size=18),
        notes_column,
    )

    refresh_notes()


ft.app(target=main)
