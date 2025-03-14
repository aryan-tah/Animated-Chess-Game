import unittest
from menu import drawMenu, drawButton
import pygame

class TestMenu(unittest.TestCase):
    # Test if the image loads correctly
    def test_image_loading(self):
        try:
            drawMenu()
        except Exception as e:
            self.fail(f"{type(e).__name__} thrown")

    #Test if the buttons are created
    def test_draw_button(self):
        screen = pygame.Surface((600,600))
        try:
            testButton = drawButton(screen, (200,200), "TEST")
        except Exception as e:
            self.fail("Failed to make buttons")

        self.assertIsInstance(testButton, pygame.Rect)
