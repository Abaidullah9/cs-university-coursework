using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace Lib_AB
{
    public class myABmath
    {
        public int sum(params int[] array)
        {

            int sum = 0;
            foreach (int i in array)
            {
                sum += i;

            }
            return sum;
        }

        public static int valucheck(int num)
        {
            if (num < 0)
            {
                return 0;
            }
            else
            {
                return num;
            }
        }
    }
}
