# package imports
import tkinter as tk
import tkinter.ttk as ttk
from PIL import Image, ImageTk

# create root window
root = tk.Tk()

# can be blender or device
view = "device"
# camera text
active_camera = "camera_25mm"
# state of cameras dropdown
is_cameras_list = False
# state of settings dropdown
is_settings_list = False
# determines state of recording button
is_recording = False

# create style
# styles: alt, default, classic, clam
style = ttk.Style()
style.theme_use('clam')

# creates a custom style under the widgets class
style.configure(
    "Device.TFrame",
    background="#ffffff",  # White background
    width=500,
    height=50
)


style.configure(
    "DeviceView.TFrame",
    background="#f2f2f2",  # White background
    height=500,
    width=1085
)

style.configure(
    "BlenderRecord.TFrame",
    background="#f2f2f2",  # White background
    height=500,
    width=1085,
    highlightbackground="red",
    highlightthickness=5
)

style.configure(
    "Device.TButton", font=("Helvetica", 14),
    background="white", foreground="black", width=10, height=1, relief="flat",
)

style.configure(
    "ViewToggle.TButton", font=("Helvetica", 10),
    background="white", foreground="black", width=10, height=1, relief="none",
)

style.configure(
    "ViewToggleActive.TButton", font=("Helvetica", 10),
    background="#c4c4c4", foreground="black", width=10, height=1, relief="none",
)

style.configure(
    "DeviceActive.TLabel", font=("Helvetica", 14),
    background="blue", foreground="white",
)
style.configure(
    "DeviceInactive.TLabel", font=("Helvetica", 14),
    background="gray", foreground="white",
)


# use map to configure styles based on state
style.map(
    "Submit.TButton", background=[('active', '#5ebd4f'), ('pressed', '#1e7e34')],
    font=[("active", ("Helvetica", 14, "bold"))]
)

# edit size
root.geometry("1085x500")

# window title
root.title("cuCamera")

# view frames
frame_device = ttk.Frame(root, style="DeviceView.TFrame")
frame_blender = ttk.Frame(root, style="DeviceView.TFrame")

def SetDeviceView():
    global view
    view = "device"
    frame_blender.pack_forget()
    frame_device.pack(expand=True, fill="both")
    toggle_1.configure(style="ViewToggleActive.TButton")
    toggle_2.configure(style="ViewToggle.TButton")
    return

def SetBlenderView():
    global view
    view = "blender"
    frame_device.pack_forget()
    frame_blender.pack(expand=True, fill="both")
    toggle_2.configure(style="ViewToggleActive.TButton")
    toggle_1.configure(style="ViewToggle.TButton")
    return

# device view
frame_one = ttk.Frame(frame_device, style="Device.TFrame")
frame_two = ttk.Frame(frame_device, style="Device.TFrame")

# DEVICE VIEW ELEMENTS
frame_three = ttk.Frame(frame_device, style="Device.TFrame")

label = tk.Label(frame_device, text="Recent Devices", font=("Arial", 14))
label_d_one = ttk.Label(frame_one, text="Connect", style="DeviceActive.TLabel")
label_d_two = ttk.Label(frame_two, text="Unavailable", style="DeviceInactive.TLabel")

device_one = ttk.Button(frame_one, text="Blender PC", style="Device.TButton", command=SetBlenderView)
device_two = ttk.Button(frame_two, text="Bickle", style="Device.TButton")

toggle_1 = ttk.Button(frame_three, text="Recent", style="ViewToggle.TButton", command=SetDeviceView)
toggle_2 = ttk.Button(frame_three, text="Connect", style="ViewToggle.TButton", command=SetBlenderView)

# BLENDER VIEW DEVICE ELEMENTS

frame_cameras = ttk.Frame(frame_blender, style="Device.TFrame")
frame_settings = ttk.Frame(frame_blender, style="Device.TFrame")
frame_zoom = ttk.Frame(frame_settings, style="Device.TFrame")
frame_motion = ttk.Frame(frame_settings, style="Device.TFrame")

# BLENDER VIEW FUNCTIONS

def ToggleCameraList():
    global is_cameras_list
    is_cameras_list = not is_cameras_list
    if is_cameras_list:
        frame_cameras.place(x=5, y=35)
        frame_cameras.lift()
    else:
        frame_cameras.place_forget()

def ChangeCameraText(name):
    global active_camera
    active_camera = name
    camera_text.configure(text=active_camera)
    if is_cameras_list:
        frame_cameras.place_forget()
    return

def ToggleSettingsList():
    global is_settings_list
    is_settings_list = not is_settings_list
    if is_settings_list:
        frame_settings.place(x=800, y=35)
        frame_settings.lift()
    else:
        frame_settings.place_forget()

def ToggleRecording():
    global is_recording
    is_recording = not is_recording
    if is_recording:
        print("Recording...")
        recording_label.place(x=505, y=400)
    else:
        print("no Recording...")
        recording_label.place_forget()


# END BLENDER VIEW FUNCTIONS

# images for blender buttons
img = Image.open("blender.png")
bg_img = ImageTk.PhotoImage(img)
bg_label = tk.Label(frame_blender, image=bg_img)

camera = Image.open("video.png")
camera_img = ImageTk.PhotoImage(camera)
camera_button = tk.Button(frame_blender, image=camera_img, command=ToggleCameraList)

record = Image.open("disc.png")
record_img = ImageTk.PhotoImage(record)
record_button = tk.Button(frame_blender, image=record_img, command=ToggleRecording)

settings = Image.open("cog.png")
settings_img = ImageTk.PhotoImage(settings)
settings_button = tk.Button(frame_blender, image=settings_img, command=ToggleSettingsList)

disconnect = Image.open("unlink.png")
disconnect_img = ImageTk.PhotoImage(disconnect)
disconnect_button = tk.Button(frame_blender, image=disconnect_img, command=SetDeviceView)

zoom = Image.open("zoom-in.png")
zoom_img = ImageTk.PhotoImage(zoom)
zoom_label = tk.Label(frame_zoom, image=zoom_img)

zoom_out = Image.open("zoom-out.png")
zoom_out_img = ImageTk.PhotoImage(zoom_out)
zoom_out_label = tk.Label(frame_zoom, image=zoom_out_img)

motion_down = Image.open("waves-arrow-down.png")
motion_down_img = ImageTk.PhotoImage(motion_down)
motion_down_label = tk.Label(frame_motion, image=motion_down_img)

motion_up = Image.open("waves-arrow-up.png")
motion_up_img = ImageTk.PhotoImage(motion_up)
motion_up_label = tk.Label(frame_motion, image=motion_up_img)

# end of images

camera_option_1 = tk.Button(frame_cameras, text="camera_18mm", command=lambda: ChangeCameraText("camera_18mm"))
camera_option_2 = tk.Button(frame_cameras, text="camera_25mm", command=lambda: ChangeCameraText("camera_25mm"))
camera_option_3 = tk.Button(frame_cameras, text="camera_35mm", command=lambda: ChangeCameraText("camera_35mm"))

zoom_slider = tk.Scale(frame_zoom, from_=0, to=100, orient="horizontal", length=200)
motion_slider = tk.Scale(frame_motion, from_=0, to=100, orient="horizontal", length=200)

recording_label = tk.Label(frame_blender, text="Recording", foreground="red", background="white", font=("Arial", 12))


# BLENDER VIEW PACK START
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

camera_button.place(x=5,y=5)
record_button.place(x=35,y=5)
settings_button.place(x=1020, y=5)
disconnect_button.place(x=1050, y=5)

zoom_out_label.pack(side="left")
frame_zoom.pack()
zoom_label.pack(side="right")

motion_up_label.pack(side="left")
frame_motion.pack()
motion_down_label.pack(side="right")

zoom_slider.pack()
motion_slider.pack()

camera_text = tk.Label(frame_blender, text=active_camera, font=("Arial", 14))
camera_text.pack(pady=5)

camera_option_1.pack()
camera_option_2.pack()
camera_option_3.pack()

# BLENDER VIEW PACK END

# DEVICE VIEW PACK START
label.pack(padx=20, pady=20)

frame_one.pack(ipadx=20)
device_one.pack(side="left")
label_d_one.pack(side="right")

frame_two.pack(ipadx=20)
device_two.pack(side="left")
label_d_two.pack(side="right")

frame_three.pack(pady=160, padx=30)
toggle_1.pack(side="left")
toggle_2.pack(side="right")
# DEVICE VIEW PACK END



SetDeviceView()


root.mainloop()