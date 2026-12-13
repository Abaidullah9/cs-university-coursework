using System;
using System.Collections.Generic;

namespace Web2_Sec_A.Models;

public partial class TblEmp
{
    public int PkEmpid { get; set; }

    public string? StrName { get; set; }

    public int? IntAge { get; set; }

    public double? FltSalary { get; set; }
}
