
import pyperclip

class CopyListener:
    """
    This class main gola is to get the last copied text from
    the clipboard and returns it as a string.
    """
    def cliped(self):
        copied_text=pyperclip.paste()
        return copied_text


copymaster=CopyListener()
print(copymaster.cliped())