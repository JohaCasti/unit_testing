import unittest
SERVER='server_a'

class TestCalculadora(unittest.TestCase):

    def test_assert(self):
        self.assertEqual(10, 10, "")
        self.assertEqual("hola", "hola")
        # self.assertTrue(2 > 1, "2 debería ser mayor que 1")
        # self.assertFalse(1 > 2, "1 no debería ser mayor que 2")
        # self.assertIsNone(None, "El valor debería ser None")
        # self.assertIsNotNone("No es None", "El valor no debería ser None")

    def test_assert_true_or_false(self):
        self.assertTrue(2 > 1, "2 debería ser mayor que 1")
        self.assertTrue(True)
        self.assertFalse(1 > 2, "1 no debería ser mayor que 2")
        self.assertFalse(False)

    def test_assert_raises(self):
        with self.assertRaises(ValueError):
            int("no es un número")

    def test_assert_in(self):
        self.assertIn(1, [1, 2, 3], "1 debería estar en la lista")
        self.assertNotIn(4, [1, 2, 3], "4 no debería estar en la lista")

    def test_assert_dicts(self):
        user = {'first_name': 'John', 'last_name': 'depredator'}
        self.assertDictEqual(
            {'first_name': 'John', 'last_name': 'depredator'}, user, "no coinciden"
        )
        self.assertSetEqual(
            {'a', 'b', 'c'}, {'c', 'b', 'a'}, "Los sets deberían ser iguales"
        )

        ###########################
    @unittest.skip("Trabajo en progreso!!")
    def test_skip(self):
        self.assertEqual("hola", "chao")

    @unittest.skipIf(SERVER == "server_b", "Saltado porque no estanos en el servidor")
    def test_skip_if(self):
        self.assertEqual(100, 100)

    @unittest.expectedFailure
    def test_expected_failure(self):
        self.assertEqual(100, 150)