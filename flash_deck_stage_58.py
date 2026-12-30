# === Stage 58: Профили пользователей ===
# Project: FlashDeck
import datetime
import hashlib
import json


class User:
    """A single application profile that owns its own decks."""

    def __init__(self, username, password):
        self.id = None
        self.username = username
        self.password_hash = self._hash_password(password)
        self.created_at = datetime.datetime.now()
        self.last_login = None

    def _hash_password(self, password):
        digest = hashlib.sha256(password.encode("utf-8")).hexdigest()
        return "v1$" + digest

    def check_password(self, password):
        return self._hash_password(password) == self.password_hash

    def activate(self, password):
        if not self.check_password(password):
            raise ValueError("invalid credentials")
        self.last_login = datetime.datetime.now()


class ProfileStore:
    """In-memory registry of user profiles and the active one."""

    def __init__(self):
        self._profiles = {}
        self._active_id = None

    def register(self, username, password):
        if username in self._profiles:
            raise ValueError("username already exists")
        user = User(username, password)
        user.id = len(self._profiles) + 1
        self._profiles[user.id] = user
        if self._active_id is None:
            self._active_id = user.id
        return user

    def login(self, username, password):
        for user in self._profiles.values():
            if user.username == username and user.check_password(password):
                user.activate(password)
                self._active_id = user.id
                return user
        raise ValueError("login failed")

    def logout(self):
        if self._active_id is not None:
            self._profiles[self._active_id].last_login = datetime.datetime.now()
            self._active_id = None

    def switch_profile(self, username, password):
        target = self.login(username, password)
        self._active_id = target.id
        return target

    def current(self):
        if self._active_id is None:
            return None
        return self._profiles[self._active_id]

    def all(self):
        return list(self._profiles.values())

    def active_id(self):
        return self._active_id


def demo_profiles():
    store = ProfileStore()
    store.register("alice", "secret-alice")
    store.register("bob", "secret-bob")
    store.switch_profile("alice", "secret-alice")
    active = store.current()
    print("active profile:", active.username)
    for user in store.all():
        print(" -", user.username, "id:", user.id)
    return store
