import os

from qgis.core import QgsMessageLog, QgsSettings

from SEILAPLAN import __version__ as current_version
from SEILAPLAN import DEBUG, PLUGIN_DIR

QGIS_SETTINGS_GROUP_PLUGINS = "app/plugin_repositories"
SEILAPLAN_PLUGIN_REPO = (
    "https://raw.githubusercontent.com/piMoll/SEILAPLAN/master/plugin.xml"
)


def versionAsInteger(version=current_version):
    """
    Converts a version string in the format 'x.y.z' into an integer for
    easier comparison.
    """
    if len(version.split(".")) != 3:
        raise ValueError
    return int("".join([f"{int(n):02d}" for n in version.split(".")]))


def removeOldSeilaplanPluginRepo():
    """
    Removes the SEILAPLAN plugin repository from the QGIS plugin settings
     after version 3.7.0 of SEILAPLAN. This is due to SEILAPLAN moving from its
     own GitHub-based repository to the official QGIS plugin repository.
    """
    if versionAsInteger() <= versionAsInteger("3.7.0"):
        return

    settings = QgsSettings()
    settings.beginGroup(QGIS_SETTINGS_GROUP_PLUGINS)
    for key in settings.childGroups():
        url = settings.value(key + "/url", "", type=str)
        if url == SEILAPLAN_PLUGIN_REPO:
            if DEBUG:
                msg = f"Found SEILAPLAN plugin repository at {key}!"
            else:
                settings.remove(key)
                msg = f"Removing old SEILAPLAN plugin repository at {url}"
            QgsMessageLog.logMessage(msg, "SEILAPLAN")
            break


def getAbsoluteIconPath(iconFileName: str):
    absPath = os.path.join(PLUGIN_DIR, "gui", "icons", iconFileName)
    if not os.path.exists(absPath):
        return str(os.path.join(PLUGIN_DIR, "gui", "icons", "icon_red.png"))
    return str(absPath)


def getAbsoluteImagePath(imageName: str, locale: str = ""):
    if locale != "":
        imgPath = os.path.join(PLUGIN_DIR, "img", f"{locale}_{imageName}")
    else:
        imgPath = os.path.join(PLUGIN_DIR, "img", imageName)

    if os.path.exists(imgPath):
        return imgPath

    if locale != "":
        return getAbsoluteImagePath(imageName, "en")
    return None
