import flet as ft
from core.engine import GameEngine

def main(page: ft.Page):
    page.title = "Quest Master Dashboard"
    # Using simple theme switching if available, otherwise just setting colors
    page.theme_mode = "dark"
    page.padding = 30

    engine = GameEngine()

    header = ft.Text("Quest Master", size=40, weight="bold", color="blue")

    # We use a container to simulate a card if ft.Card is acting up in your version
    stats_card = ft.Container(
        padding=20,
        bgcolor="#1e1e1e", # Dark grey background
        border_radius=10,
        content=ft.Column([
            ft.Text("Your Progress", size=20, weight="bold"),
            ft.Row([ft.Text("Level:"), ft.Text(str(engine.data['level']), color="yellow")],
                   alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Row([ft.Text("Total XP:"), ft.Text(str(engine.data['xp']))],
                   alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Row([ft.Text("Epic Quests:"), ft.Text(str(engine.data['epic_quests_completed']) + "/10")],
                   alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Row([ft.Text("Prestige Rank:"), ft.Text(str(engine.data['prestige_count']), color="cyan")],
                   alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ]),
    )

    difficulty_dropdown = ft.Dropdown(
        label="Difficulty",
        options=[ft.dropdown.Option(x) for x in ["Easy", "Medium", "Hard", "Epic"]],
        width=250,
    )

    def on_quest_complete(e):
        if not difficulty_dropdown.value:
            snack = ft.SnackBar(ft.Text("Select a difficulty first!"))
            page.overlay.append(snack)
            snack.open = True
            page.update()
            return

        engine.complete_quest(difficulty_dropdown.value)

        # Update the values in the card
        # Note: We rebuild the card content or directly update the controls
        stats_card.content.controls[1].controls[1].value = str(engine.data['level'])
        stats_card.content.controls[2].controls[1].value = str(engine.data['xp'])
        stats_card.content.controls[3].controls[1].value = str(engine.data['epic_quests_completed']) + "/10"
        page.update()

    page.add(
        ft.Column([
            header,
            stats_card,
            ft.Divider(),
            difficulty_dropdown,
            ft.ElevatedButton("Complete Quest", on_click=on_quest_complete, bgcolor="blue", color="white"),
        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    )

ft.app(target=main)