import argostranslate.package, argostranslate.translate

# Загрузить список доступных языков
available_packages = argostranslate.package.get_available_packages()

# Фильтровать: только English -> Russian и Russian -> English
for pkg in available_packages:
    from_code = pkg.from_code
    to_code = pkg.to_code
    if (from_code == "en" and to_code == "ru") or (from_code == "ru" and to_code == "en"):
        print(f"Installing {from_code} -> {to_code}")
        download_path = pkg.download()
        argostranslate.package.install_from_path(download_path)

