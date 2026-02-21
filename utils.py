def bind_shortcuts(root, text_widget, new_cmd, open_cmd, save_cmd):
    root.bind("<Control-n>", lambda e: new_cmd(text_widget))
    root.bind("<Control-o>", lambda e: open_cmd(text_widget))
    root.bind("<Control-s>", lambda e: save_cmd(text_widget))