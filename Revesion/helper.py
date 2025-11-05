import logging

# logger = logging.getLogger(__name__)
# # it propage the message default

# logger.propagate = False # default it is true
# logger.info("this is the helper module")

" create a basic file handler"

# logger = logging.getLogger(__name__)

# file_h = logging.FileHandler('fileh.log')
# stream_h = logging.StreamHandler()

# 'set levels'
# file_h.setLevel(logging.WARNING)
# stream_h.setLevel(logging.ERROR)

# 'set formator'

# formatter = logging.Formatter('%(name)s %(levelname)s %(message)s')

# file_h.setFormatter(formatter)
# stream_h.setFormatter(formatter)

# logger.addHandler(file_h)
# logger.addHandler(stream_h)

# logger.warning("this is warning message")
# logger.error("this is an error message")


'importing the config file'

# import logging.config
# logging.config.fileConfig('logging.conf')
# logger = logging.getLogger('simpleExample')
# logger.debug('this is a debug message')

#capturing ispecturing in your log for trouble shooting problems
' this is helpful for trouble shotting problems'

# l = [ 1,2,3,4]

# try:
#     print(l[6])
# except IndexError as e:
#     logging.error(e,exc_info=True) #exc_info shows the traceback info

" if we don't know which type of error is occuring "
# import traceback
# try:
#     l =[1,2,3]
#     print(l[4])
# except:
#     logging.error("This is an error:%s",traceback.format_exc())
    
"rotating file handler that keep the file small"

# from logging.handlers import RotatingFileHandler

# logger = logging.getLogger(__name__)
# logger.setLevel(logging.INFO)

# 'roll over after 2kb and keep backup logs app.log.1 , app.log.2 etc'
# handler = RotatingFileHandler('app.log', maxBytes=2000,backupCount=5)
# logger.addHandler(handler)

# for _ in range(10000):
#     logger.info('this is a info msg')

'creating time rotating file handler'
# from logging.handlers import TimedRotatingFileHandler
# import time

# logger = logging.getLogger(__name__)
# logger.setLevel(logging.INFO)

# 's,m,h,d,midnight,w0,w1,w2...w6'
# handler = TimedRotatingFileHandler('timeTest.log',when='s',interval=5 ,backupCount=5)
# logger.addHandler(handler)

# for _ in range(10000):
#     logger.info('this is a info msg')
#     time.sleep(5)

