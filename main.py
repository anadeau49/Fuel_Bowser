from Application import Application
from Font import Font
from Color import Color
from Menu import Menu
from FuelSelection import FuelSelection
from SceneManager import TransitType
from Texture import Texture
from FillCar import FillCar
from EmptyHoses import EmptyHoses

def main():
    app = Application()

    app.asset_manager.add("littleText", Font("assets/fonts/Formula1.ttf", 19))
    app.asset_manager.add("text", Font("assets/fonts/Formula1.ttf", 24))
    app.asset_manager.add("title", Font("assets/fonts/Formula1.ttf", 48))
    
    app.asset_manager.add("white", Color(255, 255, 255, 255))
    app.asset_manager.add("black", Color(0, 0, 0, 255))
    app.asset_manager.add("navy", Color(0, 0, 50, 255))
    app.asset_manager.add("orange", Color(255, 90, 0, 255))
    app.asset_manager.add("light_green", Color(57, 255, 20, 255))
    app.asset_manager.add("purple", Color(128, 0, 128, 255))
    
    app.asset_manager.add("fill_car", Texture("assets/textures/fill_car.png"))
    app.asset_manager.add("fill_bowser", Texture("assets/textures/fill_bowser.png"))
    app.asset_manager.add("utilities", Texture("assets/textures/utilities.png"))
    app.asset_manager.add("drain_car", Texture("assets/textures/drain_car.png"))
    app.asset_manager.add("drain_bowser", Texture("assets/textures/drain_bowser.png"))
    app.asset_manager.add("fuel_selection", Texture("assets/textures/fuel_selection.png"))
    app.asset_manager.add("manual", Texture("assets/textures/manual.png"))
    app.asset_manager.add("vitals", Texture("assets/textures/vitals.png"))
    app.asset_manager.add("empty_hoses", Texture("assets/textures/empty_hoses.png"))
    app.asset_manager.add("logo", Texture("assets/textures/logo.png"))
    app.asset_manager.add("return_arrow", Texture("assets/textures/return_arrow.png"))
    app.asset_manager.add("lock", Texture("assets/textures/lock.png"))
    app.asset_manager.add("unlock", Texture("assets/textures/unlock.png"))
        
    app.scene_manager.add_scene("FuelSelection", FuelSelection)
    app.scene_manager.add_scene("Menu", Menu)
    app.scene_manager.add_scene("FillCar", FillCar)
    app.scene_manager.add_scene("EmptyHoses", EmptyHoses)
    app.scene_manager.transition_to_scene(TransitType.PUSH, "Menu")
    app.start()

if __name__ == "__main__":
    main()