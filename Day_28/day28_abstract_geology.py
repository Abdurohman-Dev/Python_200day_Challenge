from abc import ABC, abstractmethod
class RockSample(ABC):
    def __init__(self, sample_id, location):
        self.sample_id = sample_id
        self.location = location
    @abstractmethod
    def analyze(self):
        pass
class IgneousRock(RockSample):
    def __init__(self, sample_id, location, silica_content="65%"):
        super().__init__(sample_id, location)
        self.silica_content = silica_content
    def analyze(self):
        print(f"[{self.sample_id}] Igneous Rock from {self.location} |Silica Content: {self.silica_content}")
class SedimentaryRock(RockSample):
    def __init__(self, sample_id, location, grain_size = "fine"):
        super().__init__(sample_id, location)
        self.grain_size = grain_size
    def analyze(self):
        print(f"[{self.sample_id}] Sedimentary Rock from {self.location} | Grain Size: {self.grain_size}")
class MetamorphicRock(RockSample):
    def __init__(self, sample_id, location, foliation = "foliated"):
        super().__init__(sample_id, location)
        self.foliation = foliation
    def analyze(self):
        print(f"[{self.sample_id}] Metamorphic Rock from {self.location} | Texture: {self.foliation}")
ign = IgneousRock("R-00", "Afar")
sed = SedimentaryRock("R-33", "oromia", "medium")
met = MetamorphicRock("R-88", "amhara")
samples = [ign, sed, met]
for s in samples:
    s.analyze()
# RockSample("R-77", "Afar")