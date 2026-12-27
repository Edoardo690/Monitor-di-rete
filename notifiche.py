from windows_toasts import Toast, WindowsToaster
def notifica(title: str, mex: str):
    toaster = WindowsToaster("Python")
    newToast = Toast()
    newToast.text_fields = [title, mex]
    toaster.show_toast(newToast)
