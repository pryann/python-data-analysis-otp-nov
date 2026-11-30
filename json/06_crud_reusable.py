def generate_id(items):
    return max([i["id"] for i in items], default=0) + 1


def find_item(item_id, items):
    for item in items:
        if item["id"] == item_id:
            return item


def create_item(item_payload, items):
    items.append({"id": generate_id(items), **item_payload})
    return items[-1]


def update_item(item_id, item_payload, items):
    item = find_item(item_id, items)
    if item:
        item.update(item_payload)
        return item


def delete_item(item_id, items):
    item = find_item(item_id, items)
    if item:
        items.remove(item)
        return item


print(delete_item(1))
