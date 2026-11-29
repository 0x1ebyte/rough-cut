import tkinter
from tkinter import ttk, messagebox, filedialog


WIDTH_ROOT, HEIGHT_ROOT, X_ROOT, Y_ROOT = 400,400, 400,300


if __name__ == "__main__":
    root = tkinter.Tk()
    root.title("Rough Cut")
    root.geometry(f"{WIDTH_ROOT}x{HEIGHT_ROOT}+{X_ROOT}+{Y_ROOT}")

    
    root_menubar = tkinter.Menu(root)
    root.config(menu=root_menubar)

    menu_list_video = tkinter.Menu(root_menubar, tearoff=0)
    menu_list_video.add_command(label="Add and delete audio", command=lambda: print("Add and delete audio"))
    menu_list_video.add_command(label="Scale video", command=lambda: print("Scale video")) 
    def open_window_image1video():
            img1vid_win = tkinter.Toplevel(root)
            img1vid_win.title("Image on video")
            img1vid_win.geometry("400x250")
    menu_list_video.add_command(label="Image on video", command=open_window_image1video)
    root_menubar.add_cascade(label="[Video]", menu=menu_list_video)

    menu_list_img = tkinter.Menu(root_menubar, tearoff=0)
    menu_list_img.add_command(label="Image on image", command=lambda: print("Image on image"))
    menu_list_img.add_command(label="Scale image", command=lambda: print("Scale image"))
    menu_list_img.add_command(label="Image filters", command=lambda: print("Image filters"))  
    root_menubar.add_cascade(label="[Image]", menu=menu_list_img)
    
    menu_list_audio = tkinter.Menu(root_menubar, tearoff=0)
    menu_list_audio.add_command(label="Audio filters", command=lambda: print("Audio edit"))
    menu_list_audio.add_command(label="Cut, channels, mareger", command=lambda: print("Audio edit"))
    root_menubar.add_cascade(label="[Audio]", menu=menu_list_audio)

    root.columnconfigure([0,1,2], weight=1)
    ttk.Label(text="Change video format in:").grid(column=0,row=0,sticky=tkinter.EW,padx=5,pady=5)
    video_combb = ttk.Combobox()
    video_combb.grid(column=0,row=1,sticky=tkinter.EW,padx=5,pady=5)
    ttk.Button(text="Chose video", command=lambda:print("Chose video"),state="readonly").grid(column=0,row=2,sticky=tkinter.EW,padx=5,pady=5)
    
    ttk.Label(text="Change image format in:").grid(column=1,row=0,sticky=tkinter.EW,padx=5,pady=5)
    image_combb = ttk.Combobox()
    image_combb.grid(column=1,row=1,sticky=tkinter.EW,padx=5,pady=5)
    ttk.Button(text="Chose image", command=lambda:print("Chose image"),state="readonly").grid(column=1,row=2,sticky=tkinter.EW,padx=5,pady=5)
    
    ttk.Label(text="Change audio format in:").grid(column=2,row=0,sticky=tkinter.EW,padx=5,pady=5)
    audio_combb = ttk.Combobox()
    audio_combb.grid(column=2,row=1,sticky=tkinter.EW,padx=5,pady=5)
    ttk.Button(text="Chose audio", command=lambda:print("Chose audio"),state="readonly").grid(column=2,row=2,sticky=tkinter.EW,padx=5,pady=5)
    
    root.mainloop()
