import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.my_library import saludar, sumar, validar_usuario


import pytest
from src.my_library import saludar, sumar, validar_usuario

def test_saludar():
    assert saludar("Javier") == "Hola, Javier!"

def test_sumar():
    assert sumar(2, 3) == 5

def test_validar_usuario_conexion_nula():
    assert validar_usuario(None, "user", "pass") == False
