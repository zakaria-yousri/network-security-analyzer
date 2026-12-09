def review(data):
    if not isinstance(data, list):
        raise ValueError("Records must be a list")
    rows = []
    for asset in data:
        if (
            not isinstance(asset, dict)
            or not isinstance(asset.get("host"), str)
            or not asset["host"].strip()
        ):
            raise ValueError("Each asset needs a non-empty host")
        ports = asset.get("ports")
        if not isinstance(ports, list) or any(
            type(p) is not int or not 1 <= p <= 65535 for p in ports
        ):
            raise ValueError("Ports must be integers from 1 to 65535")
        exposed = [p for p in ports if p in (21, 23, 445, 3389)]
        related = asset.get("connected_to", [])
        if not isinstance(related, list) or any(
            not isinstance(x, str) for x in related
        ):
            raise ValueError("connected_to must be a list of host labels")
        rows.append(
            [
                asset["host"],
                ", ".join(map(str, ports)),
                ", ".join(map(str, exposed)) or "None",
                (
                    "High"
                    if any(p in exposed for p in (23, 3389))
                    else "Review" if exposed else "Low"
                ),
                "Review" if exposed else "Normal",
                asset.get("ip", "Not supplied"),
                ", ".join(related) or "—",
            ]
        )
    return [
        "Asset",
        "Open ports",
        "Flagged ports",
        "Risk",
        "Status",
        "IP address",
        "Connected to",
    ], rows
