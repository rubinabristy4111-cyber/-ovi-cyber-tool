from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from datetime import datetime

TOOLS = [
    "Device Information", "Internet Check",
    "Network Scanner", "Open Port Scanner",
    "Wi-Fi Information", "IP Lookup",
    "Security Report", "Connected Devices",
    "Port Details", "Network Security",
    "Scan History", "Save Report to TXT"
]

class OviApp(App):
    def build(self):
        self.title = "OVI CYBER TOOL PRO"
        Window.clearcolor = get_color_from_hex("#101827")
        self.root_box = BoxLayout(orientation="vertical", padding=12, spacing=10)
        self.home()
        return self.root_box

    def home(self):
        self.root_box.clear_widgets()

        title = Label(
            text="[b]OVI CYBER TOOL PRO[/b]\nANDROID SECURITY TOOLKIT",
            markup=True, font_size=24, size_hint_y=None, height=90,
            color=get_color_from_hex("#38BDF8")
        )
        self.root_box.add_widget(title)

        grid = GridLayout(cols=2, spacing=8)
        for tool in TOOLS:
            btn = Button(
                text=tool, font_size=14,
                background_normal="",
                background_color=get_color_from_hex("#1E3A5F")
            )
            btn.bind(on_press=lambda instance, name=tool: self.open_tool(name))
            grid.add_widget(btn)

        self.root_box.add_widget(grid)

        lost = Button(
            text="LOST PHONE RECOVERY / IMEI REPORT",
            size_hint_y=None, height=55,
            background_normal="",
            background_color=get_color_from_hex("#9A3412")
        )
        lost.bind(on_press=lambda x: self.lost_phone())
        self.root_box.add_widget(lost)

    def open_tool(self, name):
        messages = {
            "Device Information": "Device information module.",
            "Internet Check": "Internet connectivity check module.",
            "Network Scanner": "Scan only networks you own or have permission to test.",
            "Open Port Scanner": "Check ports only on authorized devices.",
            "Wi-Fi Information": "Wi-Fi information module.",
            "IP Lookup": "Enter an IP address in the next version.",
            "Security Report": "Security report module.",
            "Connected Devices": "Detect devices on your authorized local network.",
            "Port Details": "Port information module.",
            "Network Security": "Basic network security checks.",
            "Scan History": "Scan history will appear here.",
            "Save Report to TXT": "Report export module."
        }
        self.popup(name, messages.get(name, "Coming soon."))

    def lost_phone(self):
        box = BoxLayout(orientation="vertical", padding=10, spacing=8)
        owner = TextInput(hint_text="Phone owner's name", multiline=False)
        imei = TextInput(hint_text="IMEI number (15 digits)", multiline=False)
        phone = TextInput(hint_text="Contact number", multiline=False)
        box.add_widget(owner)
        box.add_widget(imei)
        box.add_widget(phone)

        save = Button(text="Save Lost Phone Report", size_hint_y=None, height=48)
        box.add_widget(save)

        popup = Popup(title="Lost Phone Report", content=box,
                      size_hint=(0.9, 0.65))

        def save_report(instance):
            if len(imei.text.strip()) != 15 or not imei.text.strip().isdigit():
                self.popup("Error", "IMEI must contain exactly 15 digits.")
                return
            report = (
                "OVI CYBER TOOL PRO - LOST PHONE REPORT\n"
                f"Date: {datetime.now()}\n"
                f"Owner: {owner.text}\n"
                f"IMEI: {imei.text}\n"
                f"Contact: {phone.text}\n"
                "Note: IMEI alone cannot reveal live phone location.\n"
            )
            with open("lost_phone_report.txt", "a", encoding="utf-8") as f:
                f.write(report + "\n")
            popup.dismiss()
            self.popup("Saved", "Lost phone report saved.")

        save.bind(on_press=save_report)
        popup.open()

    def popup(self, title, message):
        content = BoxLayout(orientation="vertical", padding=10, spacing=10)
        content.add_widget(Label(text=message))
        close = Button(text="OK", size_hint_y=None, height=45)
        content.add_widget(close)
        popup = Popup(title=title, content=content, size_hint=(0.85, 0.4))
        close.bind(on_press=popup.dismiss)
        popup.open()

if __name__ == "__main__":
    OviApp().run()
