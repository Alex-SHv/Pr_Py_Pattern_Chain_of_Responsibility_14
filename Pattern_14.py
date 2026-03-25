from abc import ABC, abstractmethod

class ComponentWithContextualHelp(ABC):
    @abstractmethod
    def show_help(self):
        pass

class Component(ComponentWithContextualHelp):
    def __init__(self, tooltip_text=None):
        self.tooltip_text = tooltip_text
        self.container = None

    def show_help(self):
        if self.tooltip_text is not None:
            print(f"ПОДСКАЗКА: {self.tooltip_text}")
        elif self.container is not None:
            self.container.show_help()

class Container(Component):
    def __init__(self, tooltip_text=None):
        super().__init__(tooltip_text)
        self.children = []

    def add(self, child):
        self.children.append(child)
        child.container = self

class Button(Component):
    def __init__(self, x, y, w, h, text, tooltip_text=None):
        super().__init__(tooltip_text)
        self.x, self.y, self.w, self.h = x, y, w, h
        self.text = text

class Panel(Container):
    def __init__(self, x, y, w, h, modal_help_text=None):
        super().__init__()
        self.x, self.y, self.w, self.h = x, y, w, h
        self.modal_help_text = modal_help_text

    def show_help(self):
        if self.modal_help_text is not None:
            print(f"МОДАЛЬНОЕ ОКНО: {self.modal_help_text}")
        else:
            super().show_help()

class Dialog(Container):
    def __init__(self, title, wiki_page_url=None):
        super().__init__()
        self.title = title
        self.wiki_page_url = wiki_page_url

    def show_help(self):
        if self.wiki_page_url is not None:
            print(f"БРАУЗЕР: Открываем страницу {self.wiki_page_url}")
        else:
            super().show_help()
            
class ImageWidget(Component):
    def __init__(self, x, y, image_path, help_doc_path=None):
        super().__init__()
        self.x, self.y = x, y
        self.image_path = image_path
        self.help_doc_path = help_doc_path

    def show_help(self):
        if self.help_doc_path is not None:
            print(f"ФАЙЛОВАЯ СИСТЕМА: Открываем документ справки {self.help_doc_path} для изображения {self.image_path}")
        else:
            print(f"ImageWidget: Своей справки нет, передаю запрос наверх...")
            super().show_help()           
            

class Application:
    def create_ui(self):
        self.dialog = Dialog("Budget Reports")
        self.dialog.wiki_page_url = "http://wiki.example.com"

        self.avatar = ImageWidget(10, 10, "avatar.png")

        self.panel = Panel(0, 0, 400, 800)
        self.panel.modal_help_text = "Эта панель предназначена для отчетов."

        self.ok = Button(250, 760, 50, 20, "OK")
        self.ok.tooltip_text = "Это кнопка подтверждения."
        
        self.cancel = Button(320, 760, 50, 20, "Cancel")

        self.panel.add(self.ok)
        self.panel.add(self.cancel)
        self.panel.add(self.avatar)
        self.dialog.add(self.panel)

    def on_f1_key_press(self, component):
        component.show_help()

if __name__ == "__main__":
    app = Application()
    app.create_ui()

    print("1. Нажимаем F1 на кнопке OK:")
    app.on_f1_key_press(app.ok)

    print("\n2. Нажимаем F1 на кнопке Cancel :")
    app.on_f1_key_press(app.cancel)
    
    print("\n3. Нажимаем F1 на иконке аватара:")
    app.on_f1_key_press(app.avatar)

    print("\n4. Нажимаем F1 на самой панели :")
    
    app.panel.modal_help_text = None
    app.on_f1_key_press(app.panel)