import os

print("Kullanıcı kimliği:", os.getuid(), "| Ev dizini yazılabilir mi:", os.access(os.path.expanduser("~"), os.W_OK))
