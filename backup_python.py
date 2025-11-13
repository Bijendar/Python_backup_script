import os 
import datetime
import shutil

def backup_file(src,dest):
    today = datetime.date.today()
    backup_file_name   = os.path.join(dest,f'{today}.tar.gz')
    try:
      archive_path= shutil.make_archive(backup_file_name,'gztar',dest)
      print(f'✅ Backup created successfully at: {archive_path}')
      return archive_path

    except Exception as e :
       print(f'Error occured during backup: {e}')
    



source = '/home/rana/Desktop/Python/Project_pratise/To-DO/todo.py'
destination= '/home/rana/Desktop/Python/Project_pratise/To-DO/'
    
backup_file(source,destination)
