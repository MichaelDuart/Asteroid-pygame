import constants

print("constants module dict:")
for name in dir(constants):
    print(name)

print("File:", constants.__file__)
print("SCREEN_WIDTH:", getattr(constants, "SCREEN_WIDTH", None))
print("SCREEN_HEIGHT:", getattr(constants, "SCREEN_HEIGHT", None))
print("PLAYER_RADIUS:", getattr(constants, "PLAYER_RADIUS", None))
print("LINE_WIDTH:", getattr(constants, "LINE_WIDTH", None))
