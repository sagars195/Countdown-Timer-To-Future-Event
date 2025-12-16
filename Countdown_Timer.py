import wx
import wx.adv
import winsound
from datetime import datetime


class CountdownFrame(wx.Frame):
    def __init__(self):
        super().__init__(parent=None, title='COUNTDOWN TIMER', size=(900, 600))

        # Color scheme
        bg = wx.Colour(15, 20, 40)
        card = wx.Colour(10, 15, 35)
        field_bg = wx.Colour(5, 10, 25)
        text_fg = wx.Colour(240, 248, 255)
        accent = wx.Colour(0, 180, 255)

        self.SetBackgroundColour(bg)
        panel = wx.Panel(self)
        panel.SetBackgroundColour(bg)

        main_sizer = wx.BoxSizer(wx.VERTICAL)

        # Create title bar
        title_panel = wx.Panel(panel)
        title_panel.SetBackgroundColour(wx.Colour(25, 25, 60))
        title = wx.StaticText(title_panel, label="🎯 COUNTDOWN TIMER 🎯")
        title_font = wx.Font(20, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        title.SetFont(title_font)
        title.SetForegroundColour(accent)
        ts = wx.BoxSizer(wx.HORIZONTAL)
        ts.Add(title, 0, wx.ALL | wx.CENTER, 15)
        title_panel.SetSizer(ts)
        main_sizer.Add(title_panel, 0, wx.EXPAND)

        main_sizer.AddSpacer(10)

        content_sizer = wx.BoxSizer(wx.HORIZONTAL)

        # LEFT COLUMN: Event input form
        left_box = wx.StaticBox(panel, label="")
        left_sizer = wx.StaticBoxSizer(left_box, wx.VERTICAL)

        left_inner = wx.Panel(left_box)
        left_inner.SetBackgroundColour(card)
        li_sizer = wx.BoxSizer(wx.VERTICAL)

        add_title = wx.StaticText(left_inner, label="Add Event")
        add_title.SetFont(wx.Font(14, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        add_title.SetForegroundColour(accent)
        li_sizer.Add(add_title, 0, wx.ALL, 8)

        # Event name input
        event_input_panel = wx.Panel(left_inner)
        event_input_panel.SetBackgroundColour(card)
        event_sizer = wx.BoxSizer(wx.HORIZONTAL)
        event_label = wx.StaticText(event_input_panel, label="Event Name:")
        event_label.SetFont(wx.Font(11, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        event_label.SetForegroundColour(text_fg)
        self.event_input = wx.TextCtrl(event_input_panel, size=(250, -1))
        self.event_input.SetBackgroundColour(field_bg)
        self.event_input.SetForegroundColour(text_fg)
        event_sizer.Add(event_label, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 10)
        event_sizer.Add(self.event_input, 1, wx.ALL | wx.EXPAND, 10)
        event_input_panel.SetSizer(event_sizer)
        li_sizer.Add(event_input_panel, 0, wx.EXPAND | wx.ALL, 5)

        # Date picker
        date_panel = wx.Panel(left_inner)
        date_panel.SetBackgroundColour(card)
        date_sizer = wx.BoxSizer(wx.HORIZONTAL)
        date_label = wx.StaticText(date_panel, label="Select Date:")
        date_label.SetFont(wx.Font(11, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        date_label.SetForegroundColour(text_fg)
        self.date_picker = wx.adv.DatePickerCtrl(date_panel, style=wx.adv.DP_DROPDOWN)
        self.date_picker.SetBackgroundColour(field_bg)
        self.date_picker.SetForegroundColour(text_fg)
        max_date = wx.DateTime()
        max_date.Set(31, wx.DateTime.Dec, 2099)
        self.date_picker.SetRange(wx.DateTime.Today(), max_date)
        date_sizer.Add(date_label, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 10)
        date_sizer.Add(self.date_picker, 1, wx.ALL, 10)
        date_panel.SetSizer(date_sizer)
        li_sizer.Add(date_panel, 0, wx.EXPAND | wx.ALL, 5)

        # Time input (hours, minutes, seconds)
        time_panel = wx.Panel(left_inner)
        time_panel.SetBackgroundColour(card)
        time_sizer = wx.BoxSizer(wx.HORIZONTAL)

        time_label = wx.StaticText(time_panel, label="Time (HH MM SS)(24 hr format):")
        time_label.SetFont(wx.Font(11, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        time_label.SetForegroundColour(text_fg)

        self.hour_txt = wx.TextCtrl(time_panel, value="00", size=(40, -1), style=wx.TE_CENTER)
        self.minute_txt = wx.TextCtrl(time_panel, value="00", size=(40, -1), style=wx.TE_CENTER)
        self.second_txt = wx.TextCtrl(time_panel, value="00", size=(40, -1), style=wx.TE_CENTER)
        for t in (self.hour_txt, self.minute_txt, self.second_txt):
            t.SetBackgroundColour(field_bg)
            t.SetForegroundColour(text_fg)

        time_sizer.Add(time_label, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 10)
        time_sizer.Add(self.hour_txt, 0, wx.ALL, 5)
        time_sizer.Add(self.minute_txt, 0, wx.ALL, 5)
        time_sizer.Add(self.second_txt, 0, wx.ALL, 5)

        time_panel.SetSizer(time_sizer)
        li_sizer.Add(time_panel, 0, wx.EXPAND | wx.ALL, 5)

        # Add event button
        self.add_btn = wx.Button(left_inner, label="➕ Add Event")
        self.add_btn.SetBackgroundColour(wx.Colour(0, 160, 255))
        self.add_btn.SetForegroundColour(wx.Colour(0, 0, 0))
        self.add_btn.SetFont(wx.Font(11, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        self.add_btn.Bind(wx.EVT_BUTTON, self.on_add_event)
        li_sizer.Add(self.add_btn, 0, wx.ALL | wx.ALIGN_CENTER_HORIZONTAL, 10)

        left_inner.SetSizer(li_sizer)
        left_sizer.Add(left_inner, 1, wx.EXPAND | wx.ALL, 5)
        content_sizer.Add(left_sizer, 0, wx.ALL | wx.EXPAND, 10)

        # RIGHT COLUMN: Events display area
        right_box = wx.StaticBox(panel, label="")
        right_sizer = wx.StaticBoxSizer(right_box, wx.VERTICAL)

        right_inner = wx.Panel(right_box)
        right_inner.SetBackgroundColour(card)
        ri_sizer = wx.BoxSizer(wx.VERTICAL)

        my_title = wx.StaticText(right_inner, label="Your Events")
        my_title.SetFont(wx.Font(14, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        my_title.SetForegroundColour(accent)
        ri_sizer.Add(my_title, 0, wx.ALL, 8)

        # Scrollable area for displaying events
        self.scroll = wx.ScrolledWindow(right_inner, style=wx.VSCROLL)
        self.scroll.SetScrollRate(0, 20)
        self.scroll.SetBackgroundColour(wx.Colour(5, 5, 10))
        self.countdown_sizer = wx.BoxSizer(wx.VERTICAL)
        self.scroll.SetSizer(self.countdown_sizer)
        ri_sizer.Add(self.scroll, 1, wx.ALL | wx.EXPAND, 5)

        right_inner.SetSizer(ri_sizer)
        right_sizer.Add(right_inner, 1, wx.ALL | wx.EXPAND, 5)
        content_sizer.Add(right_sizer, 1, wx.ALL | wx.EXPAND, 10)

        main_sizer.Add(content_sizer, 1, wx.EXPAND)
        panel.SetSizer(main_sizer)

        # Footer with team names
        footer_panel = wx.Panel(panel)
        footer_panel.SetBackgroundColour(wx.Colour(15, 20, 40))

        footer_sizer = wx.BoxSizer(wx.HORIZONTAL)

        footer_text = wx.StaticText(
            footer_panel,
            label="Team: SAGAR S N | SHASHANK N | RAJSHEKHAR K | RAJASHEKAR T"
        )
        footer_text.SetForegroundColour(wx.Colour(120, 130, 160))
        footer_text.SetFont(wx.Font(9, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL))

        footer_sizer.AddStretchSpacer()
        footer_sizer.Add(footer_text, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 5)
        footer_panel.SetSizer(footer_sizer)

        main_sizer.Add(footer_panel, 0, wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, 5)

        # Timer to update countdowns every second
        self.timer = wx.Timer(self)
        self.Bind(wx.EVT_TIMER, self.update_all_countdowns)
        self.timer.Start(1000)

        # Store events and track which ones have already played sound
        self.events = []
        self.beeped = set()

        self.Centre()
        self.Show()

    def on_add_event(self, event):
        """Handle adding a new countdown event"""
        event_name = self.event_input.GetValue().strip()
        if not event_name:
            wx.MessageBox("Please enter an event name!", "Error", wx.OK | wx.ICON_ERROR)
            return

        # Get selected date
        wx_date = self.date_picker.GetValue()
        year, month, day = wx_date.GetYear(), wx_date.GetMonth() + 1, wx_date.GetDay()

        # Parse time inputs
        try:
            h = int(self.hour_txt.GetValue())
            m = int(self.minute_txt.GetValue())
            s = int(self.second_txt.GetValue())
        except ValueError:
            wx.MessageBox("Time must be numbers (HH, MM, SS).", "Error", wx.OK | wx.ICON_ERROR)
            return

        # Validate time values
        if not (0 <= h <= 23 and 0 <= m <= 59 and 0 <= s <= 59):
            wx.MessageBox("Time must be in 24-hour format (0-23, 0-59, 0-59).", "Error", wx.OK | wx.ICON_ERROR)
            return

        # Create datetime object
        try:
            target_datetime = datetime(year, month, day, h, m, s)
        except ValueError as e:
            wx.MessageBox(f"Invalid date/time: {e}", "Error", wx.OK | wx.ICON_ERROR)
            return

        # Ensure the date is in the future
        if target_datetime <= datetime.now():
            wx.MessageBox("Please select a future date and time!", "Error", wx.OK | wx.ICON_ERROR)
            return

        # Create event card UI
        event_card = wx.Panel(self.scroll)
        event_card.SetBackgroundColour(wx.Colour(20, 20, 35))
        ep_sizer = wx.BoxSizer(wx.HORIZONTAL)

        left = wx.BoxSizer(wx.VERTICAL)
        name_text = wx.StaticText(event_card, label=f"📅 {event_name}")
        name_text.SetFont(wx.Font(14, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        name_text.SetForegroundColour(wx.Colour(0, 180, 255))
        left.Add(name_text, 0, wx.ALL, 5)

        countdown_text = wx.StaticText(event_card, label="Calculating...")
        countdown_text.SetFont(wx.Font(18, wx.FONTFAMILY_MODERN, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        countdown_text.SetForegroundColour(wx.Colour(0, 255, 127))
        left.Add(countdown_text, 0, wx.ALL, 5)

        ep_sizer.Add(left, 1, wx.ALL | wx.EXPAND, 10)

        # Delete button
        delete_btn = wx.Button(event_card, label="🗑️ Delete")
        delete_btn.SetBackgroundColour(wx.Colour(220, 20, 60))
        delete_btn.SetForegroundColour(wx.Colour(240, 248, 255))
        ep_sizer.Add(delete_btn, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 10)

        event_card.SetSizer(ep_sizer)

        # Store event data
        data = {
            'name': event_name,
            'datetime': target_datetime,
            'panel': event_card,
            'name_text': name_text,
            'countdown_text': countdown_text,
            'delete_btn': delete_btn
        }
        self.events.append(data)

        # Bind delete button
        delete_btn.Bind(wx.EVT_BUTTON, lambda evt, ed=data: self.on_delete_event(ed))

        # Add to scrollable area
        self.countdown_sizer.Add(event_card, 0, wx.ALL | wx.EXPAND, 5)
        self.scroll.Layout()
        self.scroll.FitInside()

        # Reset input fields
        self.event_input.SetValue("")
        self.hour_txt.SetValue("00")
        self.minute_txt.SetValue("00")
        self.second_txt.SetValue("00")

    def on_delete_event(self, data):
        """Handle deleting an event"""
        if data in self.events:
            self.events.remove(data)
            self.beeped.discard(id(data))
        data['panel'].Destroy()
        self.scroll.Layout()
        self.scroll.FitInside()

    def update_all_countdowns(self, event):
        """Update all countdown timers every second"""
        now = datetime.now()
        for data in self.events[:]:
            target = data['datetime']
            
            # Check if event time has been reached
            if now >= target:
                key = id(data)
                if key not in self.beeped:
                    # Display celebration message
                    data['countdown_text'].SetLabel("🎉 EVENT TIME! 🎉")
                    data['countdown_text'].SetForegroundColour(wx.Colour(255, 215, 0))
                    data['name_text'].SetLabel(f"🎊 {data['name']} is here! 🎊")
                    data['name_text'].SetForegroundColour(wx.Colour(255, 99, 71))
                    self.beeped.add(key)
                    # Play sound notification
                    try:
                        winsound.PlaySound("SystemExclamation", winsound.SND_ALIAS | winsound.SND_ASYNC)
                    except:
                        pass
            else:
                # Calculate remaining time
                delta = target - now
                years = delta.days // 365
                rem_days = delta.days % 365
                months = rem_days // 30
                days = rem_days % 30
                hours, rem = divmod(delta.seconds, 3600)
                minutes, seconds = divmod(rem, 60)

                # Build countdown string
                parts = []
                if years > 0:
                    parts.append(f"{years}y")
                if months > 0 or years > 0:
                    parts.append(f"{months}mo")
                if days > 0 or months > 0 or years > 0:
                    parts.append(f"{days}d")
                parts.append(f"{hours:02d}h")
                parts.append(f"{minutes:02d}m")
                parts.append(f"{seconds:02d}s")

                data['countdown_text'].SetLabel(" ".join(parts))

                # Color based on urgency (red: <1hr, orange: <1day, green: >1day)
                if delta.days == 0 and hours < 1:
                    data['countdown_text'].SetForegroundColour(wx.Colour(255, 99, 71))
                elif delta.days == 0:
                    data['countdown_text'].SetForegroundColour(wx.Colour(255, 165, 0))
                else:
                    data['countdown_text'].SetForegroundColour(wx.Colour(0, 255, 127))


if __name__ == '__main__':
    app = wx.App()
    CountdownFrame()
    app.MainLoop()
