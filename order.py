class Order:
    all = []

    def __init__(self, customer, coffee, price):
        self.customer = self._validate_customer(customer)
        self.coffee = self._validate_coffee(coffee)
        self.price = self._validate_price(price)
        Order.all.append(self)

    def _validate_customer(self, customer):
        from customer import Customer
        if not isinstance(customer, Customer):
            raise TypeError("customer must be an instance of Customer class.")
        return customer

    def _validate_coffee(self, coffee):
        from coffee import Coffee
        if not isinstance(coffee, Coffee):
            raise TypeError("coffee must be an instance of Coffee class.")
        return coffee

    def _validate_price(self, price):
        if not isinstance(price, (int, float)):
            raise TypeError("price must be a number.")
        price = float(price)
        if 1.0 <= price <= 10.0:
            return price
        else:
            raise ValueError("price should be between 1.0 and 10.0.")
