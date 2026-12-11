from abc import ABC, abstractmethod

class Notification(ABC):
    def __init__(self, message):
        self.message = message
    @abstractmethod
    def send(self):
        pass
class EmailNotification(Notification):
    def send(self):
        print(f"Sending email notification: {self.message}")
class SMSNotification(Notification):
    def send(self):
        print(f"Sending SMS notification: {self.message}")
class PushNotification(Notification):
    def send(self):
        print(f"Sending push notification: {self.message}")
if __name__ == "__main__":
    notifications = [
        EmailNotification("You have a new email!"),
        SMSNotification("You have a new SMS!"),
        PushNotification("You have a new push notification!")
    ]

    for notification in notifications:
        notification.send()