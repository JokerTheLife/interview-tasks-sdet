from decimal import Decimal

from main.lava.sdet.katas.order_calculator import OrderCalculator


def sample() -> OrderCalculator.OrderLine:
    return OrderCalculator.OrderLine(name="sample", unit_price=Decimal("25.00"), quantity=5)


class TestOrderCalculator:
    def test_order_calculator_zero(self):
        order_calculator = OrderCalculator()

        assert order_calculator.total(lines=[]) == Decimal(0.00)
