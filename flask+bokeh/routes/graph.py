from datetime import datetime, timedelta
from flask import redirect, render_template, request, url_for
from app import app
from forms import GraphForm
from forms.choices import coerce_metric
from renderers import render_csv, render_graph


@app.route('/', methods=['GET', 'POST'])
@app.route('/graph', methods=['GET', 'POST'])
def graph():

    context = {}
    metrics = []
    if 'metrics' in request.args:
        metrics = [coerce_metric(metric) for metric in request.args.getlist('metrics')]
    format = request.args.get('format', 'graph')
    form = GraphForm()
    if request.method == 'POST':
        if form.validate():
            context['metrics'] = form.metrics.data
            context['start'] = datetime.combine(form.start_date.data, form.start_time.data)
            context['end'] = datetime.combine(form.end_date.data, form.end_time.data)
            if form.csv.data:
                context['format'] = 'csv'
            elif form.json.data:
                context['format'] = 'json'
            else:
                context['format'] = 'graph'
            return redirect(url_for('graph', **context))
    if 'start' in request.args and 'end' in request.args:
        start = datetime.strptime(request.args.get('start').split('.')[0], '%Y-%m-%d %H:%M:%S')
        end = datetime.strptime(request.args.get('end').split('.')[0], '%Y-%m-%d %H:%M:%S')
    else:
        now = datetime.now()
        start = now - timedelta(seconds=86400)
        end = now + timedelta(seconds=3600)
    context['start'] = start
    context['end'] = end
    form.start_date.data = start.date()
    form.start_time.data = start.time()
    form.end_date.data = end.date()
    form.end_time.data = end.time()
    form.metrics.data = ['{},{}'.format(metric[0], metric[1]) for metric in metrics]
    context['form'] = form
    if format == 'csv':
        content = render_csv(logdir=app.config['LOG_DIR'], metrics=metrics, start=start, end=end) if request.method == 'GET' else ''
    elif format == 'json':
        content = '', '', ''
    else:
        options = {'plot_width': 600, 'plot_height': 200, 'sizing_mode': 'scale_width'}
        content = render_graph(logdir=app.config['LOG_DIR'], metrics=metrics, start=start, end=end, options=options) if request.method == 'GET' else ''
    context['format'] = format
    context['content'] = content
    return render_template('graph', **context)
