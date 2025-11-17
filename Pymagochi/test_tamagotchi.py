"""
Test script to verify the Tamagotchi game functionality
"""

from src.models.tamagotchi import Tamagotchi
from src.controllers.tamagotchi_controller import TamagotchiController


def test_tamagotchi_creation():
    """Test Tamagotchi creation"""
    print("🧪 Test 1: Tamagotchi Creation")
    tama = Tamagotchi("TestTama")
    assert tama.name == "TestTama"
    assert tama.hunger == 50
    assert tama.energy == 100
    assert tama.mood == 50
    assert tama.cleanliness == 100
    assert tama.alive == True
    print("✅ Creation OK\n")


def test_actions():
    """Test Tamagotchi actions"""
    print("🧪 Test 2: Tamagotchi Actions")
    tama = Tamagotchi("TestTama")
    ctrl = TamagotchiController(tama)

    # Test feed
    print("   Testing feed...")
    hunger_before = tama.hunger
    ctrl.feed()
    assert tama.hunger < hunger_before
    print("   ✅ Feed works")

    # Test sleep
    print("   Testing sleep...")
    tama.energy = 50
    energy_before = tama.energy
    ctrl.sleep()
    assert tama.energy > energy_before
    print("   ✅ Sleep works")

    # Test play
    print("   Testing play...")
    mood_before = tama.mood
    ctrl.play()
    assert tama.mood > mood_before
    print("   ✅ Play works")

    # Test clean
    print("   Testing clean...")
    tama.cleanliness = 50
    cleanliness_before = tama.cleanliness
    ctrl.clean()
    assert tama.cleanliness > cleanliness_before
    print("   ✅ Clean works\n")


def test_evolution():
    """Test automatic evolution"""
    print("🧪 Test 3: Automatic Evolution")
    tama = Tamagotchi("TestTama")
    ctrl = TamagotchiController(tama)

    age_before = tama.age
    hunger_before = tama.hunger
    energy_before = tama.energy

    ctrl.auto_evolution()

    assert tama.age > age_before
    assert tama.hunger > hunger_before
    assert tama.energy < energy_before
    print("✅ Automatic evolution OK\n")


def test_game_over():
    """Test game over conditions"""
    print("🧪 Test 4: Game Over Conditions")

    # Test death by starvation
    tama = Tamagotchi("TestTama")
    ctrl = TamagotchiController(tama)
    tama.hunger = 100
    dead, reason = ctrl.check_game_over()
    assert dead == True
    assert "starv" in reason.lower()
    print("   ✅ Game over by starvation detected")

    # Test death by exhaustion
    tama = Tamagotchi("TestTama")
    ctrl = TamagotchiController(tama)
    tama.energy = 0
    dead, reason = ctrl.check_game_over()
    assert dead == True
    assert "exhaust" in reason.lower()
    print("   ✅ Game over by exhaustion detected")

    # Test death by depression
    tama = Tamagotchi("TestTama")
    ctrl = TamagotchiController(tama)
    tama.mood = 0
    dead, reason = ctrl.check_game_over()
    assert dead == True
    assert "depress" in reason.lower()
    print("   ✅ Game over by depression detected")

    # Test death by illness
    tama = Tamagotchi("TestTama")
    ctrl = TamagotchiController(tama)
    tama.cleanliness = 0
    dead, reason = ctrl.check_game_over()
    assert dead == True
    assert "dirty" in reason.lower() or "illness" in reason.lower()
    print("   ✅ Game over by illness detected\n")


def test_save_load():
    """Test save and load"""
    print("🧪 Test 5: Save and Load")

    # Create and save
    tama = Tamagotchi("TestSave")
    tama.hunger = 75
    tama.energy = 45
    tama.age = 10
    ctrl = TamagotchiController(tama)
    ctrl.save("test_save.json")
    print("   ✅ Save created")

    # Load
    tama_loaded = TamagotchiController.load("test_save.json")
    assert tama_loaded is not None
    assert tama_loaded.name == "TestSave"
    assert tama_loaded.hunger == 75
    assert tama_loaded.energy == 45
    assert tama_loaded.age == 10
    print("   ✅ Load successful")

    # Clean up
    import os
    if os.path.exists("test_save.json"):
        os.remove("test_save.json")
    print("   ✅ Test file cleaned up\n")


def test_display():
    """Test status display"""
    print("🧪 Test 6: Status Display")
    tama = Tamagotchi("TestTama")
    ctrl = TamagotchiController(tama)

    status = ctrl.display_status()
    assert "TestTama" in status
    assert "Hunger" in status
    assert "Energy" in status
    assert "Mood" in status
    assert "Cleanliness" in status
    print("✅ Status display OK\n")


def main():
    """Run all tests"""
    print("\n" + "=" * 60)
    print("🎮 TAMAGOTCHI GAME TESTS")
    print("=" * 60 + "\n")

    try:
        test_tamagotchi_creation()
        test_actions()
        test_evolution()
        test_game_over()
        test_save_load()
        test_display()

        print("=" * 60)
        print("✅ ALL TESTS PASSED!")
        print("=" * 60)
        print("\n🎉 The Tamagotchi game works correctly!")
        print("\nYou can now launch the game with:")
        print("   python main.py\n")

    except AssertionError as e:
        print(f"\n❌ ERROR: A test failed")
        print(f"Details: {e}\n")
    except Exception as e:
        print(f"\n❌ Unexpected ERROR: {e}\n")


if __name__ == '__main__':
    main()
