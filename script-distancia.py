import requests
import urllib.parse

route_url = "https://graphhopper.com/api/1/route?"

key = "2414934a-ed33-4019-867b-566d958930ff"  


def geocoding(location, key):
    while location == "":
        location = input("Ingrese nuevamente la ciudad: ")

    geocode_url = "https://graphhopper.com/api/1/geocode?"
    url = geocode_url + urllib.parse.urlencode({
        "q": location,
        "limit": "1",
        "key": key,
        "locale": "es"
    })

    replydata = requests.get(url)
    json_data = replydata.json()
    json_status = replydata.status_code

    if json_status == 200 and len(json_data["hits"]) != 0:
        json_data = requests.get(url).json()
        lat = json_data["hits"][0]["point"]["lat"]
        lng = json_data["hits"][0]["point"]["lng"]
        name = json_data["hits"][0]["name"]
        value = json_data["hits"][0]["osm_value"]

        country = json_data["hits"][0]["country"] if "country" in json_data["hits"][0] else ""
        state = json_data["hits"][0]["state"] if "state" in json_data["hits"][0] else ""

        if len(state) != 0 and len(country) != 0:
            new_loc = name + ", " + state + ", " + country
        elif len(state) != 0:
            new_loc = name + ", " + country
        else:
            new_loc = name

        print("URL de Geocoding para " + new_loc + " (Tipo de ubicación: " + value + ")\n" + url)

    else:
        lat = "null"
        lng = "null"
        new_loc = location

        if json_status != 200:
            print("Estado de la API Geocoding: " + str(json_status))
            print("Mensaje de error: " + json_data["message"])

    return json_status, lat, lng, new_loc


while True:

    print("\n+++++++++++++++++++++++++++++++++++++++++++++")
    print("Medios de transporte disponibles")
    print("+++++++++++++++++++++++++++++++++++++++++++++")
    print("car, bike, foot")
    print("+++++++++++++++++++++++++++++++++++++++++++++")

    profile = ["car", "bike", "foot"]

    vehicle = input("Seleccione un medio de transporte (car, bike, foot) o presione s para salir: ")

    if vehicle == "s":
        break

    elif vehicle in profile:
        vehicle = vehicle

    else:
        vehicle = "car"
        print("No ingresó un medio de transporte válido. Se utilizará car.")

    loc1 = input("Ciudad de Origen (Chile): ")

    if loc1 == "s":
        break

    orig = geocoding(loc1, key)

    loc2 = input("Ciudad de Destino (Argentina): ")

    if loc2 == "s":
        break

    dest = geocoding(loc2, key)

    print("=================================================")

    if orig[0] == 200 and dest[0] == 200:

        op = "&point=" + str(orig[1]) + "%2C" + str(orig[2])
        dp = "&point=" + str(dest[1]) + "%2C" + str(dest[2])

        paths_url = route_url + urllib.parse.urlencode({
            "key": key,
            "vehicle": vehicle,
            "locale": "es"
        }) + op + dp

        paths_status = requests.get(paths_url).status_code
        paths_data = requests.get(paths_url).json()

        print("Estado de la API: " + str(paths_status))
        print("URL de la ruta:")
        print(paths_url)

        print("=================================================")
        print("Ruta desde " + orig[3] + " hasta " + dest[3] + " utilizando " + vehicle)
        print("=================================================")

        if paths_status == 200:

            miles = (paths_data["paths"][0]["distance"]) / 1000 / 1.61
            km = (paths_data["paths"][0]["distance"]) / 1000

            sec = int(paths_data["paths"][0]["time"] / 1000 % 60)
            min = int(paths_data["paths"][0]["time"] / 1000 / 60 % 60)
            hr = int(paths_data["paths"][0]["time"] / 1000 / 60 / 60)

            print("Distancia recorrida: {0:.1f} millas / {1:.1f} km".format(miles, km))
            print("Duración del viaje: {0:02d}:{1:02d}:{2:02d}".format(hr, min, sec))

            print("=================================================")
            print("Narrativa del viaje:")
            print("=================================================")

            for each in range(len(paths_data["paths"][0]["instructions"])):
                path = paths_data["paths"][0]["instructions"][each]["text"]
                distance = paths_data["paths"][0]["instructions"][each]["distance"]

                print("{0} ( {1:.1f} km / {2:.1f} millas )".format(
                    path,
                    distance / 1000,
                    distance / 1000 / 1.61
                ))

            print("=================================================")

        else:
            print("Mensaje de error: " + paths_data["message"])
            print("*************************************************")
