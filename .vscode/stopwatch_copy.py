from time import monotonic
from textual import on
from textual.app import App, ComposeResult
from textual.reactive import reactive
from textual.containers import ScrollableContainer, Container
from textual.widgets import Footer, Header, Button, Static

# from textual.widgets import Image
# To write CSS inside
# we can do :
# CSS """  WRITE STYLES WHICH YOU WANT  """


"""Custom TimeDisplay widget"""


class TimeDisplay(Static):
    time_elapsed = reactive(0)

    def on_mount(self):
        self.accumulated_time = 0
        self.start_time = monotonic()
        self.update_timer = self.set_interval(
            1 / 60, self.update_time_elapsed, pause=True
        )
        # har 60 seconds mai call hoga

        # accumulated_time = 0

        # start_time=monotonic()

        # time_elapsed=reactive(0)

    # def on_mount(self):
    #       self.update_timer= self.set_interval( 1/60 , self.update_time_elapsed ,pause=True)
    #        # har 60 seconds mai call hoga

    def update_time_elapsed(self):
        self.time_elapsed = self.accumulated_time + (monotonic() - self.start_time)

    def watch_time_elapsed(self):
        time = self.time_elapsed
        # time,seconds=divmod(time,60)
        # hours,minutes=divmod(time,60)

        total = self.time_elapsed

        minutes, seconds = divmod(total, 60)
        hours, minutes = divmod(minutes, 60)

        time_string = f"{hours:02.0f}:{minutes:02.0f}:{seconds:05.2f}"
        self.update(time_string)

    def start(self):
        """Start keeping track of time elapsed."""

        self.start_time = monotonic()
        self.update_timer.resume()

    def stop(self):
        """stop keeping track  of trime elapsed"""
        # self.time_elapsed = monotonic() - self.start_time
        # self.accumulated_time += self.time_elapsed

        elapsed = monotonic() - self.start_time
        self.accumulated_time += elapsed
        self.time_elapsed = self.accumulated_time

        self.update_timer.pause()

    def reset(self):
        """Reset the time elapsed"""
        self.accumulated_time = 0
        self.time_elapsed = 0
        self.start_time = monotonic()


class Stopwatch(Container):
    """Custom stopwatch widget"""

    @on(Button.Pressed, "#start_btn")
    def start_stopwatch(self):
        self.add_class("started")
        self.query_one(TimeDisplay).start()

    @on(Button.Pressed, "#stop_btn")
    def stop_stopwatch(self):
        self.remove_class("started")
        self.query_one(TimeDisplay).stop()

    @on(Button.Pressed, "#reset_btn")
    def reset_stopwatch(self):
        self.query_one(TimeDisplay).reset()

    def compose(self):
        # yield Image("photo.png")
        yield Button("Start", classes="-success", id="start_btn")
        yield Button("Stop", classes="-error hidden", id="stop_btn")
        yield Button("Reset", classes="reset hidden", id="reset_btn")
        # yield TimeoutError()
        yield TimeDisplay("00:00:00:00", id="time", classes="hidden")


class StopwatchApp(App):
    CSS_PATH = "stopwatch.css"  # link to external CSS f ile

    # Define key bindings
    BINDINGS = [
        ("q", "quit", "Quit the app"),  # press q to quit
        ("d", "toggle_dark_mode", "Toggle dark mode"),  # press d to toggle dark/light
        ("a", "add_stopwatch", "Add"),
        ("r", "remove_stopwatch", "Remove"),
    ]

    # BINDINGS =[ (key, action_name, description) ]
    @on(Button.Pressed, "#stop_all")
    def stop_all(self):
        for stopwatch in self.query(Stopwatch):
            if stopwatch.has_class("started"):
                stopwatch.remove_class("started")
                stopwatch.query_one(TimeDisplay).stop()

    def compose(self) -> ComposeResult:
        # ComposeResult in Textual is basically a type hint that tells Python (and Textual itself) what kind of values your compose() method will yield.
        # what widgets is this app composed of?
        # compose() is the method that compose (builds) the UI layout
        self.dark = False

        yield Header(show_clock=True)
        yield Footer()
        yield Button("Stop All", id="stop_all")
        # Note agar hum header, footer swap honge tabbhi header upar hi rhega
        # lekin button jis order mai lagaenge voo uss hi order mai lagega

        # Navbar container
        #   yield Horizontal(
        #         Button("Home", classes="nav-btn"),
        #         Button("About", classes="nav-btn"),
        #         Button("Settings", classes="nav-btn"),
        #         classes="navbar"
        #     )

        with ScrollableContainer(id="stopwatches"):
            yield Stopwatch()
            yield Stopwatch()
            yield Stopwatch()

    #   Methood 2 for the same
    #   yield ScrollableContainer(
    #       Stopwatch(),
    #       Stopwatch(),
    #       Stopwatch(),
    #       id="stopwatches",
    #   )
    def action_toggle_dark_mode(self):
        self.dark = not self.dark

    def action_add_stopwatch(self):
        stopwatch = Stopwatch()
        container = self.query_one("#stopwatches")
        container.mount(stopwatch)
        stopwatch.scroll_visible()

    def action_remove_stopwatch(self):
        stopwatches = list(self.query(Stopwatch))

        if stopwatches:
            sw = stopwatches[-1]

            if sw.has_class("started"):
                sw.query_one(TimeDisplay).stop()

            sw.remove()


if __name__ == "__main__":
    StopwatchApp().run()
    # Stopwatch().run() # This will not run.


# class StopwatchApp(App): ...
# class AnotherApp(App): ...

# # Only one can run at a time
# StopwatchApp().run()
# # AnotherApp().run()   # would run instead if you uncomment
