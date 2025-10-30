class UspdModel:
  def __init__(self, id: int, address: str, access_level: str, password: str):
    self.id: int = id
    self.address: str = address
    self.access_level: str = access_level
    self.password: str = password