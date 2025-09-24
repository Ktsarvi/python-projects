import tkinter as tk  # For creating the GUI
from tkinter import ttk  # For advanced GUI widgets
import sys  # For system-related functionality (exit the application)
import psutil as pt  # For accessing system and hardware information


# Class to handle CPU and RAM statistics
class CpuBar:
    def __init__(self):
        # Retrieve the number of physical and logical CPU cores
        self.cpu_count = pt.cpu_count(logical=False)
        self.cpu_count_logical = pt.cpu_count()

    # Return CPU usage for each core
    def cpu_percent_return(self):
        return pt.cpu_percent(percpu=True)

    # Return RAM usage statistics
    def ram_usage(self):
        return pt.virtual_memory()

    # Return overall CPU usage percentage
    def cpu_one_return(self):
        return pt.cpu_percent()


# Class for configuring widgets and updating data dynamically
class Configure_widjets:
    # Configure the progress bars and labels to display CPU and RAM usage
    def configure_cpu_bar(self):
        r = self.cpu.cpu_percent_return()
        for i in range(self.cpu.cpu_count_logical):
            # Update each core's usage label and progress bar
            self.list_label[i].configure(text=f'core{i + 1} usage: {r[i]}%')
            self.list_pbar[i].configure(value=r[i])

        r2 = self.cpu.ram_usage()
        # Update the RAM usage label and progress bar
        self.ram_lab.configure(
            text=f'RAM usage: {r2[2]}%, used: {round(r2[3] / 1048576)} Mb,\n available: {round(r2[1] / 1048576)} Mb')
        self.ram_bar.configure(value=r2[2])
        # Schedule the next update after 250ms
        self.wheel = self.after(500, self.configure_cpu_bar)

    # Toggle the window border visibility
    def configure_win(self):
        if self.wm_overrideredirect():
            self.overrideredirect(False)
        else:
            self.overrideredirect(True)
        self.update()

    # Clear all widgets in the window
    def clear_win(self):
        for i in self.winfo_children():
            i.destroy()

    # Configure a minimal view of the window with limited information
    def configure_minimal_win(self):
        # Update CPU and RAM usage in minimal view
        self.bar_one.configure(value=self.cpu.cpu_one_return())
        self.ram_bar.configure(value=self.cpu.ram_usage()[2])
        # Schedule the next update after 250ms
        self.wheel = self.after(500, self.configure_minimal_win)


# Main application class inheriting from Tk and Configure_widjets
class Application(tk.Tk, Configure_widjets):
    def __init__(self):
        tk.Tk.__init__(self)
        # Configure window properties
        self.attributes('-alpha', 1)  # Full opacity
        self.attributes('-topmost', True)  # Always on top
        self.overrideredirect(True)  # No title bar or borders
        self.resizable(False, False)  # Fixed size
        self.title('CPU RAM activity')  # Window title

        self.cpu = CpuBar()  # Initialize CPU and RAM monitoring class
        self.run_set_ui()  # Set up the initial UI

    # Initialize UI setup
    def run_set_ui(self):
        self.set_ui()  # Create the main UI
        self.make_bar_cpu_usage()  # Create CPU usage bars
        self.configure_cpu_bar()  # Start updating the bars

    # Create the main UI elements
    def set_ui(self):
        # Exit button
        exit_button = ttk.Button(self, text='Exit', command=self.app_exit)
        exit_button.pack(fill=tk.X)

        # Manual configuration options
        self.bar2 = ttk.LabelFrame(self, text='Manual')
        self.bar2.pack(fill=tk.X)

        # Combobox for window options
        self.combo_win = ttk.Combobox(self.bar2,
                                      values=['hide', "don't hide", 'min'],
                                      width=9, state='readonly')
        self.combo_win.current(1)
        self.combo_win.pack(side=tk.LEFT)

        # Button to toggle window visibility
        ttk.Button(self.bar2, text='move', command=self.configure_win).pack(side=tk.LEFT)

        # Frame for CPU and RAM statistics
        self.bar = ttk.LabelFrame(self, text='Power')
        self.bar.pack(fill=tk.BOTH)

        # Bind mouse events and combobox selection
        self.bind_class('Tk', '<Enter>', self.enter_mouse)
        self.bind_class('Tk', '<Leave>', self.leave_mouse)
        self.combo_win.bind('<<ComboboxSelected>>', self.choice_combo)

    # Create a minimal view of the window
    def make_minimal_win(self):
        # Progress bars for overall CPU and RAM usage
        self.bar_one = ttk.Progressbar(self, length=100)
        self.bar_one.pack(side=tk.LEFT)

        self.ram_bar = ttk.Progressbar(self, length=100)
        self.ram_bar.pack(side=tk.LEFT)

        # Buttons for switching views and toggling window visibility
        ttk.Button(self, text='full', width=5,
                   command=self.make_full_win).pack(side=tk.RIGHT)

        ttk.Button(self, text='move', width=5,
                   command=self.configure_win).pack(side=tk.RIGHT)

        self.update()
        self.configure_minimal_win()  # Start updating minimal view

    # Create CPU usage bars for each core
    def make_bar_cpu_usage(self):
        ttk.Label(self.bar,
                  text=f'physical cores: {self.cpu.cpu_count}, logical cores: {self.cpu.cpu_count_logical}',
                  anchor=tk.CENTER).pack(fill=tk.X)

        # Initialize labels and progress bars for each core
        self.list_label = []
        self.list_pbar = []

        for i in range(self.cpu.cpu_count_logical):
            self.list_label.append(tk.Label(self.bar, anchor=tk.CENTER))
            self.list_pbar.append(ttk.Progressbar(self.bar, length=100))

        # Pack each label and progress bar into the UI
        for i in range(self.cpu.cpu_count_logical):
            self.list_label[i].pack(fill=tk.X)
            self.list_pbar[i].pack(fill=tk.X)

        # Add RAM usage display
        self.ram_lab = ttk.Label(self.bar, text='', anchor=tk.CENTER)
        self.ram_lab.pack(fill=tk.X)
        self.ram_bar = ttk.Progressbar(self.bar, length=100)
        self.ram_bar.pack(fill=tk.X)

    # Show the window when the mouse enters
    def enter_mouse(self, event):
        if self.combo_win.current() == 0 or 1:
            self.geometry('')

    # Hide the window when the mouse leaves (for 'hide' mode)
    def leave_mouse(self, event):
        if self.combo_win.current() == 0:
            self.geometry(f'{self.winfo_width()}x5')

    # Handle combobox selection for different modes
    def choice_combo(self, event):
        if self.combo_win.current() == 2:  # 'min' mode
            self.enter_mouse('')
            self.unbind_class('Tk', '<Enter>')
            self.unbind_class('Tk', '<Leave>')
            self.combo_win.unbind('<<ComboboxSelected>>')
            self.after_cancel(self.wheel)  # Stop updates
            self.clear_win()  # Clear the window
            self.update()
            self.make_minimal_win()  # Switch to minimal view

    # Switch back to full view
    def make_full_win(self):
        self.after_cancel(self.wheel)  # Stop updates
        self.clear_win()  # Clear the window
        self.update()
        self.run_set_ui()  # Reinitialize the full UI
        self.enter_mouse('')
        self.combo_win.current(1)  # Set combobox to "don't hide"

    # Exit the application
    def app_exit(self):
        self.destroy()  # Destroy the window
        sys.exit()  # Exit the application


# Run the application
if __name__ == "__main__":
    root = Application()
    root.mainloop()