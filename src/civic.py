from morham import *
def main(out):
 out.exposure=Exposure('civic')
 morham(out)
 from royalexchange import terrace,exchange
 terrace(out)
 exchange(out)
 out.exposure.save()
if __name__=='__main__':
 with File('civic') as out:main(out)
