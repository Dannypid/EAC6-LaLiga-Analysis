"""
Mòdul de tests per a l'exercici 6.
"""
import sys
import os
import unittest
import pandas as pd

# Li diem a Python que pugi un nivell (..) i entri a 'src' per trobar el codi
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

# Ara ja podem importar la funció sense que Python es queixi
from exercises import ex6

class TestExercici6(unittest.TestCase):
    """Classe que conté els tests per les funcions de l'ex6."""

    def test_fun_total_goals(self):
        """
        Comprova que la funció fun_total_goals suma correctament
        els gols locals (FTHG) i visitants (FTAG).
        """
        dades_ficticies = {
            'FTHG': [2, 0],
            'FTAG': [1, 3]
        }
        df_test = pd.DataFrame(dades_ficticies)

        h_goals, a_goals, t_goals = ex6.fun_total_goals(df_test)

        self.assertEqual(h_goals, 2, "Error: La suma de gols locals falla.")
        self.assertEqual(a_goals, 4, "Error: La suma de gols visitants falla.")
        self.assertEqual(t_goals, 6, "Error: La suma de gols totals falla.")

if __name__ == '__main__':
    unittest.main()