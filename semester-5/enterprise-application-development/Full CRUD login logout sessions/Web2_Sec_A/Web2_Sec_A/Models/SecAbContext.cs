using System;
using System.Collections.Generic;
using Microsoft.EntityFrameworkCore;

namespace Web2_Sec_A.Models;

public partial class SecAbContext : DbContext
{
    public SecAbContext()
    {
    }

    public SecAbContext(DbContextOptions<SecAbContext> options)
        : base(options)
    {
    }

    public virtual DbSet<TblEmp> TblEmps { get; set; }

    public virtual DbSet<TblLogin> TblLogins { get; set; }

    protected override void OnConfiguring(DbContextOptionsBuilder optionsBuilder)
//#warning To protect potentially sensitive information in your connection string, you should move it out of source code. You can avoid scaffolding the connection string by using the Name= syntax to read it from configuration - see https://go.microsoft.com/fwlink/?linkid=2131148. For more guidance on storing connection strings, see https://go.microsoft.com/fwlink/?LinkId=723263.
        => optionsBuilder.UseSqlServer("Server=(localdb)\\MSSQLLocalDB;Initial Catalog=SEC_AB;Integrated Security=True;Connect Timeout=30;Encrypt=False;Trust Server Certificate=False;Application Intent=ReadWrite;Multi Subnet Failover=False");

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        modelBuilder.Entity<TblEmp>(entity =>
        {
            entity.HasKey(e => e.PkEmpid).HasName("PK__tbl_emp__3B8CDAF505106EB1");

            entity.ToTable("tbl_emp");

            entity.Property(e => e.PkEmpid).HasColumnName("pk_empid");
            entity.Property(e => e.FltSalary).HasColumnName("flt_salary");
            entity.Property(e => e.IntAge).HasColumnName("int_age");
            entity.Property(e => e.StrName)
                .HasMaxLength(50)
                .IsUnicode(false)
                .HasColumnName("str_name");
        });

        modelBuilder.Entity<TblLogin>(entity =>
        {
            entity.HasKey(e => e.PkUid).HasName("PK__tbl_logi__D03479EDB4526E39");

            entity.ToTable("tbl_login");

            entity.Property(e => e.PkUid).HasColumnName("pk_uid");
            entity.Property(e => e.StrPassword)
                .HasMaxLength(50)
                .IsUnicode(false)
                .HasColumnName("str_password");
            entity.Property(e => e.StrUname)
                .HasMaxLength(50)
                .IsUnicode(false)
                .HasColumnName("str_uname");
        });

        OnModelCreatingPartial(modelBuilder);
    }

    partial void OnModelCreatingPartial(ModelBuilder modelBuilder);
}
