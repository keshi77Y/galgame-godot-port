# Standalone in-memory transition model. No game or UI dependencies.
extends SceneTree

var panel := "play"
var line_id := 0
var history: Array = []
var quick: Dictionary = {}

func dispatch(key: String) -> String:
    if panel == "hidden" and key in ["back", "tap"]:
        panel = "play"
        return "restore_text"
    if panel == "bar_off" and key == "old_toolbar_tap":
        panel = "play"
        return "wake"
    if key == "back" and panel in ["settings", "menu"]:
        panel = "menu" if panel == "settings" else "play"
        return "close"
    if panel == "menu" and key == "settings":
        panel = "settings"
        return "open"
    if panel != "play":
        return "blocked"
    match key:
        "hide":
            panel = "hidden"
            return "hide_text"
        "bar_timeout":
            panel = "bar_off"
            return "auto_hide"
        "menu":
            panel = "menu"
            return "open"
        "qload":
            if quick.is_empty():
                return "empty"
            line_id = quick["line"]
            history = quick["history"].duplicate()
            return "loaded"
        "qsave":
            quick = {"line": line_id, "history": history.duplicate()}
            return "saved"
        "tap":
            history.append(line_id)
            line_id += 1
            return "advance"
        "skip":
            # All new lines in this fixture start unread.
            return "stop_unread"
    return "blocked"

func _initialize() -> void:
    var keys = JSON.parse_string(FileAccess.get_file_as_string("res://input.json"))
    var steps := []
    for key in keys:
        var action := dispatch(key)
        steps.append([key, action, line_id, panel, history.size()])
    var output := FileAccess.open("res://result.json", FileAccess.WRITE)
    output.store_string(JSON.stringify({"steps": steps}))
    output.close()
    quit()
