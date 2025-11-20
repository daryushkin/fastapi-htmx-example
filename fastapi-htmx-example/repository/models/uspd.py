class UspdModel:
  def __init__(self, props: tuple[int, str, str, str]):
    self.id: int = props[0]
    self.address: str = props[1]
    self.access_level: str = props[2]
    self.password: str = props[3]
