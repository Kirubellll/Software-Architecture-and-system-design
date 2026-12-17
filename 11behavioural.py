# observer pattern : notify everyone when there is a change

class OrderTracker:
    def __init__(self, order_id: str):
        self.order_id = order_id
        self.status = "Created"
        self._subscribers = []

    def subscribe(self, subscriber) -> None:
        self._subscribers.append(subscriber)

    def set_status(self, new_status: str) -> None:
        self.status = new_status
        self._notify()

    def _notify(self) -> None:
        for subscriber in self._subscribers:
            subscriber.update(self.order_id, self.status)


class CustomerApp:
    def update(self, order_id: str, status: str) -> None:
        print(f"[App Push] Order {order_id} is now: {status}")


class KitchenOrWarehouseLog:
    def update(self, order_id: str, status: str) -> None:
        print(f"[Log] Recorded status '{status}' for order {order_id}")


tracker = OrderTracker("ORD-101")
tracker.subscribe(CustomerApp())
tracker.subscribe(KitchenOrWarehouseLog())

tracker.set_status("Packed")
tracker.set_status("Out for Delivery")