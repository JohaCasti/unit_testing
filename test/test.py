def calculate_total(products):
    total = 0
    for product in products:
        total += product['price']
    return total


def test_calulate_total_with_list():
    print('prueba')
    assert calculate_total([]) == 0

def calulate_total_single_product():
    products = [
        {
            'name': 'Product 1', 'price': 5
        }
    ]
    print(calculate_total(products))
    assert calculate_total(products) == 5










    
    
if __name__ == "__main__":
    test_calulate_total_with_list()
    calulate_total_single_product()