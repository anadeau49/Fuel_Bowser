from Application import Application
from Font    import Font
from Color   import Color
from Menu import Menu
from SceneManager import TransitType

def main():
    app = Application(800, 600, "Bowser")

    app.asset_manager.add("littleText", Font("assets/font/RobotoRegular.ttf", 10))
    app.asset_manager.add("text",       Font("assets/font/RobotoRegular.ttf", 24))
    app.asset_manager.add("title",      Font("assets/font/RobotoRegular.ttf", 48))
    
    app.asset_manager.add("white",       Color(255, 255, 255, 255))
    app.asset_manager.add("black",       Color(  0,   0,   0, 255))
    app.asset_manager.add("navy",        Color(  0,   0, 128, 255))
    app.asset_manager.add("orange",      Color(255, 165,   0, 255))
    app.asset_manager.add("light_green", Color(144, 238, 144, 255))
    
    app.scene_manager.add_scene("menu", Menu())
    app.scene_manager.transition_to_scene(TransitType.PUSH, "Menu")
    app.start()

if __name__ == "__main__":
    main()