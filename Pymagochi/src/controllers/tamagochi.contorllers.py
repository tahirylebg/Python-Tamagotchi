# Fonctions contrôleurs pour manipuler un objet Tamagochi (utiliser les méthodes du modèle)

def feedTamagochi(tamagotchi, food=None):
    """Nourrit le Tamagochi. Le paramètre `food` est optionnel et peut modifier le message."""
    if not hasattr(tamagotchi, 'nourrir'):
        raise AttributeError("L'objet fourni n'est pas un Tamagochi valide")
    result = tamagotchi.nourrir()
    if food:
        return f"{result} (nourriture: {food})"
    return result


def sleepTamagochi(tamagotchi, hours=1):
    """Fait dormir le Tamagochi. On peut spécifier le nombre d'heures pour amplifier l'effet."""
    if not hasattr(tamagotchi, 'dormir'):
        raise AttributeError("L'objet fourni n'est pas un Tamagochi valide")
    # Utilise la méthode du modèle une fois puis adapte selon hours
    # la méthode dormir augmente l'énergie de 40 et la faim de 15 par appel
    for _ in range(max(1, int(hours))):
        tamagotchi.dormir()
    return f"{tamagotchi.name} a dormi pendant {hours} heure(s). Énergie: {tamagotchi.energie}"


def playWithTamagochi(tamagotchi, duration=1):
    """Joue avec le Tamagochi. `duration` peut influencer l'effet (nombre d'interactions)."""
    if not hasattr(tamagotchi, 'jouer'):
        raise AttributeError("L'objet fourni n'est pas un Tamagochi valide")
    # Appeler jouer au moins une fois, mais limiter pour éviter de vider l'énergie trop vite
    times = max(1, int(duration))
    last_msg = None
    for _ in range(times):
        last_msg = tamagotchi.jouer()
        # si trop fatigué la méthode renvoie un message et n'applique pas de changement
        if isinstance(last_msg, str) and 'trop fatigu' in last_msg:
            break
    return last_msg


def updateTamgochiStatus(tamagotchi):
    """Met à jour les jauges (appel automatique par tour)."""
    if not hasattr(tamagotchi, 'update_jauges'):
        raise AttributeError("L'objet fourni n'est pas un Tamagochi valide")
    tamagotchi.update_jauges()
    return tamagotchi.get_status()


def checkIfTamagochiAlive(tamagotchi):
    """Vérifie la vie du Tamagochi et retourne la raison de la mort ou None si vivant."""
    if not hasattr(tamagotchi, 'check_alive'):
        raise AttributeError("L'objet fourni n'est pas un Tamagochi valide")
    reason = tamagotchi.check_alive()
    return reason if reason else True


def attackTamagochi(tamagotchi):
    """Fait attaquer le Tamagochi (retourne les dégâts générés)."""
    if not hasattr(tamagotchi, 'attaquer'):
        raise AttributeError("L'objet fourni n'est pas un Tamagochi valide")
    return tamagotchi.attaquer()


def receiveDamageTamagochi(tamagotchi, damage):
    """Applique des dégâts au Tamagochi et renvoie son statut après coup."""
    if not hasattr(tamagotchi, 'recevoir_degats'):
        raise AttributeError("L'objet fourni n'est pas un Tamagochi valide")
    tamagotchi.recevoir_degats(int(damage))
    # vérifier si mort
    reason = tamagotchi.check_alive()
    return {'pv': tamagotchi.pv, 'alive': tamagotchi.alive, 'death_reason': reason}


def healTamagochi(tamagotchi, amount):
    """Soigne le Tamagochi d'une certaine quantité de PV."""
    if not hasattr(tamagotchi, 'soigner'):
        raise AttributeError("L'objet fourni n'est pas un Tamagochi valide")
    tamagotchi.soigner(int(amount))
    return {'pv': tamagotchi.pv, 'pv_max': getattr(tamagotchi, 'pv_max', None)}


def getTamagochiStatus(tamagotchi):
    """Retourne le statut complet du Tamagochi (dictionnaire)."""
    if not hasattr(tamagotchi, 'get_status'):
        raise AttributeError("L'objet fourni n'est pas un Tamagochi valide")
    return tamagotchi.get_status()


def __str__Tamagochi(tamagotchi):
    """Retourne la représentation en chaîne du Tamagochi (utilise __str__ du modèle)."""
    return str(tamagotchi)
