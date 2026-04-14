def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    if not artifacts:
        raise ValueError("artifacts list is not provided")
    for artifact in artifacts:
        if "power" not in artifact:
            raise ValueError("Each artifact must have a power key")
    return sorted(artifacts, key=lambda a: a['power'], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    if not mages:
        raise ValueError("mages list is not provided")
    for mage in mages:
        if "power" not in mage:
            raise ValueError("Each mage must have a power key")
    return list(filter(lambda m: m['power'] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    if not spells:
        raise ValueError("spells list is not provided")
    return list(map(lambda s: f"* {s} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    if not mages:
        raise ValueError("mages list is not provided")
    for mage in mages:
        if "power" not in mage:
            raise ValueError("Each mage must have a power key")
    return {
        "max_power": max(mages, key=lambda m: m["power"]).get("power"),
        "min_power": min(mages, key=lambda m: m["power"]).get("power"),
        "avg_power": round(sum(m["power"] for m in mages) / len(mages), 2)
    }


def main() -> None:
    try:
        artifacts = [
            {'name': 'Ice Wand', 'power': 101, 'type': 'weapon'},
            {'name': 'Ice Wand', 'power': 91, 'type': 'weapon'},
            {'name': 'Wind Cloak', 'power': 991, 'type': 'weapon'},
            {'name': 'Ice Wand', 'power': 96, 'type': 'armor'}
            ]
        mages = [
            {'name': 'Ash', 'power': 85, 'element': 'fire'},
            {'name': 'Luna', 'power': 57, 'element': 'shadow'},
            {'name': 'Luna', 'power': 93, 'element': 'earth'},
            {'name': 'Ash', 'power': 57, 'element': 'ice'},
            {'name': 'Kai', 'power': 54, 'element': 'shadow'}
            ]
        spells = ['heal', 'freeze', 'flash', 'shield']
        print("\nTesting artifact sorter...")
        sorted_artifacts = artifact_sorter(artifacts)
        print(" comes before ".join([f"{a['name']} ({a['power']} power)"
                                     for a in sorted_artifacts]))

        print("\nTesting power filter...")
        filter_mages = power_filter(mages, 60)
        print(filter_mages)

        print("\nTesting spell transformer...")
        print(" ".join(spell_transformer(spells)))

        print("\nTesting mage stats")
        print(mage_stats(mages))

    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
