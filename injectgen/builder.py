from jinja2 import Environment, FileSystemLoader

env = Environment(
    loader=FileSystemLoader('templates'),
    trim_blocks=True,
    lstrip_blocks=True
)

def render_template(
    name,
    shellcode,
    pid=None,
    random_pid=False,
    build_type="exe",
    dll_entry=None
):
    """Render the template with given variables."""
    template = env.get_template(f'{name}.tpl')
    return template.render(
        SHELLCODE=shellcode,
        pid=pid,
        random_pid=random_pid,
        build_type=build_type,
        dll_entry=dll_entry
    )
