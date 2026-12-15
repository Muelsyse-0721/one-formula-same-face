import os

TEXT = """LOCK verbatim;change [slots] only.
FACE=Mara Voss,34:long-oval face,high cheekbones,narrow jaw,straight hairline,black centre-part jaw bob;wide-set almond hazel eyes,one eye-width apart;low straight brows,long nose,full mouth,left-cheek mole,matte olive skin,fine pores.
STYLE/LIGHT=35mm editorial photo,teal/amber/cream only,soft grain,low contrast;soft key camera-left 45°,3200K,amber rim right,shadows right,catchlight 10 o'clock.
TEMPLATE:[FACE]+[STYLE/LIGHT]+[SCENE=rainy tram stop][POSE=3/4,chin level][WARDROBE=cream trench][CAMERA=50mm waist-up];photoreal,no text.
3 SCENES,swap slots:1 tram,trench,looks left;2 library,green sweater,reading;3 rooftop dusk,black blazer,arms crossed—same Mara.
REUSE:swap FACE+name;keep style/light/slots for any character.
CHECK pass/fail:mole left?eye gap/shape,brows,nose,mouth,hairline same?key left,catchlight 10,rim right?palette teal/amber/cream only?grain,not plastic?hands 5 fingers,eyes matched?Any NO=reject;same seed,change one slot.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
