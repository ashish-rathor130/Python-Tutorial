import logging
import logging.config

# loger = logging.getLogger(__name__)
# loger.info("welcome to jumanji")

"CREATING HANDLER"

# loger = logging.getLogger(__name__)

# stream_h = logging.StreamHandler()
# file_h = logging.FileHandler('file.log')

# ' LEVEL AND THE FORMAT'

# stream_h.setLevel(logging.WARNING)
# file_h.setLevel(logging.ERROR)

# formater = logging.Formatter('%(name)s - %(levelname)s - %(message)s')

# stream_h.setFormatter(formater)
# file_h.setFormatter(formater)

# loger.addHandler(stream_h)
# loger.addHandler(file_h)

# loger.warning('this is a warning')
# loger.error("this is an error")
 
 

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
