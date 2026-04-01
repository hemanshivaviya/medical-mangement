from django import template

register = template.Library()

@register.simple_tag
def status_class(status):
    if status.lower() in ['delivered', 'completed', 'available', 'Approved']:
        return 'success'
    
    elif status.lower() in ['canceled', 'cancelled','failed', 'rejected', 'sold', 'Out of Stock', 'Expired']:
        return 'danger'
    
    elif status.lower() in ['processing', 'pending', 'Low Stock']:
        return 'warning'
    
    elif status.lower() in ['shipped', 'out for delivery', 'confirmed']:
        return 'info'

    else:
        return 'dark'