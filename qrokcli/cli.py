import click
from qrokcli.groq import GroqClient

@click.group()
@click.option('--api-key', envvar='GROQ_API_KEY', help='Groq API key')
@click.pass_context
def cli(ctx, api_key):
    ctx.obj = GroqClient(api_key)

@cli.command()
@click.pass_context
def version(ctx):
    click.echo('Groq CLI version 1.0.0')

@cli.command()
@click.pass_context
def models(ctx):
    models = ctx.obj.list_models()
    for model in models:
        click.echo(model)

@cli.command()
@click.argument('model')
@click.option('--input', required=True, help='Input JSON')
@click.pass_context
def run(ctx, model, input):
    response = ctx.obj.run_model(model, input)
    click.echo(response)

if __name__ == '__main__':
    cli()