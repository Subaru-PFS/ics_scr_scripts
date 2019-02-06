import datetime


def datetime_range(start, stop, *args, **kwargs):
    """A 'range' function for datetime.
       
       datetime_range(start, stop)
       datetime_range(start, stop, step)
       datetime_range(start, stop, years=years, months=months)
    """

    if len(kwargs) > 0:
        if len(args) > 0:
            raise TypeError('\'step\' and \'months\' cannot be specified together')
        years, months = 0, 0
        for key in kwargs:
            if key == 'years':
                years = kwargs['years']
            elif key == 'months':
                months = kwargs['months']
            else:
                raise TypeError('invalid keyword argument \'{}\''.format(key))
        months += 12 * years
        if months == 0:
            raise ValueError('\'months\' must not be zero')
        if start < stop and months > 0:
            while start < stop:
                yield start
                year = start.year
                month = start.month + months
                while month > 12:
                    year += 1
                    month -= 12
                start = start.replace(year=year, month=month)
        elif start > stop and months < 0:
            while start > stop:
                yield start
                year = start.year
                month = start.month + months
                while month < 1:
                    year -= 1
                    month += 12
                start = start.replace(year=year, month=month)
    else:
        if len(args) > 1:
            raise TypeError('more than 3 positional arguments given')
        step = args[0] if len(args) == 1 else datetime.timedelta(days=1)
        if step == datetime.timedelta():
            raise ValueError('\'step\' must not be zero')
        if start < stop and step > datetime.timedelta():
            while start < stop:
                yield start
                start += step
        elif start > stop and step < datetime.timedelta():
            while start > stop:
                yield start
                start += step
